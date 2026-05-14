from typing import List, Dict, Any
from src.core.agent_interface import BaseAgent
from src.core.rule_engine.engine import RuleEngine
from src.core.contracts.types import VerdictResult, FinalResponse

class FinanceDomainAgent(BaseAgent):
    def __init__(self, rules_path: str = "config/rules/finance"):
        self.rules_path = rules_path
        self.engine = RuleEngine(rules_path)
        self.required_fields = ["project_budget_lakhs", "estimated_cost_lakhs", "contingency_percent"]

    def can_handle(self, domain: str) -> bool:
        return domain.lower() == "finance"

    def get_required_fields(self) -> List[str]:
        return self.required_fields

    def validate(self, params: Dict[str, Any]) -> FinalResponse:
        context = {"jurisdiction": params.get("jurisdiction")}
        
        all_verdicts = []
        is_allowed = True
        reasons = []
        citations = []

        standard_elements = ["contingency_percent"]
        for element in standard_elements:
            value = params.get(element)
            verdicts = self.engine.evaluate(element, value, context)
            for v in verdicts:
                all_verdicts.append(v)
                if not v.is_allowed:
                    is_allowed = False
                    reasons.append(v.reason)

        budget = params.get("project_budget_lakhs")
        cost = params.get("estimated_cost_lakhs")
        
        if budget is not None and cost is not None:
            if cost > budget:
                is_allowed = False
                reason = f"FAIL: estimated_cost_lakhs ({cost}) exceeds project_budget_lakhs ({budget})."
                reasons.append(reason)
                all_verdicts.append(VerdictResult(
                    is_allowed=False,
                    reason=reason,
                    applied_rules=["FIN_BUDGET_001"]
                ))
            else:
                all_verdicts.append(VerdictResult(
                    is_allowed=True,
                    reason="Budget compliance met.",
                    applied_rules=["FIN_BUDGET_001"]
                ))
        
        for rule in self.engine.rules:
            if rule.citation:
                citations.append(f"{rule.source}: {rule.citation}")
        
        if not any("FIN_BUDGET_001" in s for s in citations):
             citations.append("Standard Financial Compliance: Project estimated cost should not exceed approved budget")

        if is_allowed:
            main_reason = "All financial requirements met." if all_verdicts else "No specific financial rules applied."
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
            metadata={"domain": "finance", "params_checked": list(params.keys())}
        )
