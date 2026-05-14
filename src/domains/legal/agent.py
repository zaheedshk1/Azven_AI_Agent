from typing import List, Dict, Any
from src.core.agent_interface import BaseAgent
from src.core.rule_engine.engine import RuleEngine
from src.core.contracts.types import VerdictResult, FinalResponse

class LegalDomainAgent(BaseAgent):
    def __init__(self, rules_path: str = "config/rules/legal"):
        self.rules_path = rules_path
        self.engine = RuleEngine(rules_path)
        self.required_fields = ["contract_type", "notice_period_days", "termination_clause_present"]

    def can_handle(self, domain: str) -> bool:
        return domain.lower() == "legal"

    def get_required_fields(self) -> List[str]:
        return self.required_fields

    def validate(self, params: Dict[str, Any]) -> FinalResponse:
        context = {
            "contract_type": params.get("contract_type"),
            "jurisdiction": params.get("jurisdiction")
        }
        
        elements_to_check = ["notice_period_days"]
        
        all_verdicts = []
        is_allowed = True
        reasons = []
        citations = []
        
        for rule in self.engine.rules:
            if rule.citation and rule.element in elements_to_check:
                citations.append(f"{rule.source}: {rule.citation}")

        for element in elements_to_check:
            value = params.get(element)
            verdicts = self.engine.evaluate(element, value, context)
            
            for v in verdicts:
                all_verdicts.append(v)
                if not v.is_allowed:
                    is_allowed = False
                    reasons.append(v.reason)
        
        if is_allowed:
            main_reason = "All legal requirements met." if all_verdicts else "No specific legal rules applied."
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
            metadata={"domain": "legal", "params_checked": list(params.keys())}
        )
