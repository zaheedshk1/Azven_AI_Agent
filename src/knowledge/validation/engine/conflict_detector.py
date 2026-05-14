import uuid
from typing import List, Dict, Any, Optional
from src.knowledge.validation.models.conflict_model import ConflictModel
from src.knowledge.validation.engine.jurisdiction_resolver import JurisdictionResolver

class ConflictDetector:
    """
    Detects contradictory rules in the knowledge base.
    """
    def __init__(self, rules: List[Any]):
        self.rules = rules

    def detect_conflicts(self) -> List[ConflictModel]:
        conflicts = []
        # Group rules by subcategory to limit comparisons
        grouped = self._group_by_subcategory()

        for subcat, cat_rules in grouped.items():
            for i in range(len(cat_rules)):
                for j in range(i + 1, len(cat_rules)):
                    rule_a = cat_rules[i]
                    rule_b = cat_rules[j]
                    
                    # Detect logical conflicts in constraints
                    found_conflicts = self._compare_rules(rule_a, rule_b)
                    conflicts.extend(found_conflicts)
        
        return conflicts

    def _group_by_subcategory(self) -> Dict[str, List[Any]]:
        groups = {}
        for rule in self.rules:
            # Handle both RuleModel and dict
            subcat = getattr(rule, 'subcategory', None) or rule.get('subcategory', 'unknown')
            if subcat not in groups:
                groups[subcat] = []
            groups[subcat].append(rule)
        return groups

    def _compare_rules(self, rule_a: Any, rule_b: Any) -> List[ConflictModel]:
        conflicts = []
        
        # Get data regardless of object type
        a_id = getattr(rule_a, 'rule_id', None) or rule_a.get('rule_id')
        b_id = getattr(rule_b, 'rule_id', None) or rule_b.get('rule_id')
        a_jur = getattr(rule_a, 'jurisdiction', None) or rule_a.get('jurisdiction')
        b_jur = getattr(rule_b, 'jurisdiction', None) or rule_b.get('jurisdiction')
        a_constraints = getattr(rule_a, 'constraints', None) or rule_a.get('constraints', {})
        b_constraints = getattr(rule_b, 'constraints', None) or rule_b.get('constraints', {})

        # Compare constraints
        for key in a_constraints:
            if key in b_constraints:
                val_a = a_constraints[key]
                val_b = b_constraints[key]

                # Simple numeric conflict detection
                if isinstance(val_a, (int, float)) and isinstance(val_b, (int, float)):
                    if val_a != val_b:
                        # Conflict detected
                        winner_idx = JurisdictionResolver.resolve_winner(a_jur, b_jur)
                        winner = a_id if winner_idx == 1 else (b_id if winner_idx == 2 else None)
                        
                        conflicts.append(ConflictModel(
                            conflict_id=str(uuid.uuid4()),
                            rule_a=a_id,
                            rule_b=b_id,
                            parameter=key,
                            severity="HIGH" if winner is None else "MEDIUM",
                            winner=winner,
                            jurisdiction_priority=(winner_idx != 0),
                            reason=f"Numerical mismatch for {key}: {val_a} vs {val_b}"
                        ))
        
        return conflicts
