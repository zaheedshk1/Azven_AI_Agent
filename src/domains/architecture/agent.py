import os
from typing import List, Dict, Any
from src.core.agent_interface import BaseAgent
from src.core.rule_engine.engine import RuleEngine
from src.core.contracts.types import VerdictResult, FinalResponse

class ArchitectureDomainAgent(BaseAgent):
    def __init__(self, rules_path: str = "config/rules/architecture"):
        self.rules_path = rules_path
        self.engine = RuleEngine(rules_path)
        self.required_fields = ["corridor_width", "staircase_width", "building_type", "occupancy"]

    def can_handle(self, domain: str) -> bool:
        return domain.lower() == "architecture"

    def get_required_fields(self) -> List[str]:
        return self.required_fields

    def validate(self, params: Dict[str, Any]) -> FinalResponse:
        context = {
            "building_type": params.get("building_type"),
            "occupancy": params.get("occupancy"),
            "jurisdiction": params.get("jurisdiction")
        }
        
        elements_to_check = ["corridor_width", "staircase_width"]
        
        all_verdicts = []
        is_allowed = True
        reasons = []
        citations = []
        
        # In RuleEngine, we already have Rule objects.
        for rule in self.engine.rules:
            if rule.citation and rule.element in elements_to_check:
                citations.append(f"{rule.source}: {rule.citation}")

        for element in elements_to_check:
            value = params.get(element)
            if value is None:
                continue
                
            verdicts = self.engine.evaluate(element, value, context)
            
            for v in verdicts:
                all_verdicts.append(v)
                if not v.is_allowed:
                    is_allowed = False
                    reasons.append(v.reason)
        
        if not all_verdicts:
            main_reason = "No elements provided for validation."
            is_allowed = False # Or True? Let's say False to be safe if nothing was checked.
            if any(k in params for k in ["building_type", "jurisdiction"]):
                 # If we only have context, it's insufficient for architectural check
                 main_reason = "INSUFFICIENT_DATA: No architectural elements (corridor/staircase) provided."
        elif is_allowed:
            main_reason = "All architectural requirements met."
        else:
            main_reason = "; ".join(reasons)

        aggregated_verdict = VerdictResult(
            is_allowed=is_allowed,
            reason=main_reason,
            applied_rules=[r for v in all_verdicts for r in v.applied_rules]
        )

        return FinalResponse(
            content=main_reason,
            sources=list(set(citations)),
            verdict=aggregated_verdict,
            metadata={"domain": "architecture", "params_checked": list(params.keys())}
        )
