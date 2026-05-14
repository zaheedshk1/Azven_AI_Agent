import json
import os
from typing import Any, Dict, List, Optional
from src.core.contracts.types import Rule, VerdictResult
from src.core.jurisdiction.resolver import RuleResolver

class RuleEngine:
    def __init__(self, rules_dir: str):
        self.rules_dir = rules_dir
        self.rules: List[Rule] = []
        self.resolver = RuleResolver()
        self._load_rules()

    def _load_rules(self):
        """Loads all JSON rules from the specified directory and its subdirectories."""
        if not os.path.exists(self.rules_dir):
            return

        for root, _, files in os.walk(self.rules_dir):
            for filename in files:
                if filename.endswith(".json"):
                    path = os.path.join(root, filename)
                    try:
                        with open(path, "r") as f:
                            data = json.load(f)
                            if isinstance(data, list):
                                for item in data:
                                    self.rules.append(self._to_rule(item))
                            else:
                                self.rules.append(self._to_rule(data))
                    except (json.JSONDecodeError, IOError) as e:
                        print(f"Error loading rule {path}: {e}")

    def _to_rule(self, data: Dict[str, Any]) -> Rule:
        return Rule(
            id=data.get("rule_id", "unknown"),
            element=data.get("element", ""),
            min_value=data.get("min_value"),
            max_value=data.get("max_value"),
            unit=data.get("unit", ""),
            condition=data.get("condition", {}),
            source=data.get("source", "NBC"),
            version=data.get("version", ""),
            section=data.get("section", ""),
            citation=data.get("citation", "")
        )

    def evaluate(self, element: str, value: Any, context: Dict[str, Any]) -> List[VerdictResult]:
        """
        Evaluates a value against resolved rules.
        Filters by jurisdiction if provided in context.
        """
        jurisdiction = context.get("jurisdiction")
        occupancy = context.get("occupancy")
        
        # 1. Filter rules by element, condition, AND jurisdiction (if specified)
        candidate_rules = []
        for r in self.rules:
            if r.element != element:
                continue
            
            # If a specific jurisdiction is requested, only allow rules from that source 
            if jurisdiction and jurisdiction.upper() not in r.source.upper():
                continue

            # Check condition
            matches_context = True
            for key, expected_val in r.condition.items():
                # Special handling for occupancy thresholds in conditions
                if key == "min_occupancy":
                    if occupancy is None or occupancy < expected_val:
                        matches_context = False
                        break
                elif key == "max_occupancy":
                    if occupancy is None or occupancy > expected_val:
                        matches_context = False
                        break
                elif context.get(key) != expected_val:
                    matches_context = False
                    break
            
            if matches_context:
                candidate_rules.append(r)

        # 2. Priority / Override Logic: High Occupancy overrides Base Rule
        if element == "corridor_width" and occupancy and occupancy > 100:
            high_occ_rules = [r for r in candidate_rules if "HIGH_OCCUPANCY" in r.id]
            if high_occ_rules:
                # If high-occupancy rules match, they take precedence over base rules
                candidate_rules = high_occ_rules

        # 3. Resolve conflicts (Strictness/Priority)
        resolved_rules = self.resolver.resolve_conflicts(candidate_rules)
        
        results = []
        for r in resolved_rules:
            is_allowed = True
            reason = f"Requirement met as per {r.source}."
            
            # Dynamic Rule Intelligence: Check if min_value depends on occupancy
            target_min = r.min_value
            if r.condition.get("scale_by_occupancy") and occupancy:
                # Example intelligence: width increases with occupancy
                scale_factor = r.condition.get("scale_factor", 0.5)
                target_min = r.min_value + (occupancy * scale_factor)

            if value is None:
                is_allowed = False
                reason = "INSUFFICIENT_DATA: Value is missing."
            else:
                if target_min is not None and value < target_min:
                    is_allowed = False
                    reason = f"FAIL: {element} ({value}{r.unit}) is less than minimum {target_min}{r.unit} (Source: {r.source})."
                elif r.max_value is not None and value > r.max_value:
                    is_allowed = False
                    reason = f"FAIL: {element} ({value}{r.unit}) exceeds maximum {r.max_value}{r.unit} (Source: {r.source})."

            results.append(VerdictResult(
                is_allowed=is_allowed,
                reason=reason,
                applied_rules=[r.id]
            ))

        return results
