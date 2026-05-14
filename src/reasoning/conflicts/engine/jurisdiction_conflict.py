from typing import List, Dict, Any, Optional
from src.knowledge.validation.engine.jurisdiction_resolver import JurisdictionResolver

class JurisdictionConflictEngine:
    """
    Handles conflicts arising from overlapping jurisdictional authorities.
    """
    @staticmethod
    def resolve_overlap(jur_a: str, jur_b: str, rule_a: str, rule_b: str) -> Dict[str, Any]:
        winner_idx = JurisdictionResolver.resolve_winner(jur_a, jur_b)
        
        if winner_idx == 1:
            winner = jur_a
            winning_rule = rule_a
            reason = f"{jur_a} has higher precedence than {jur_b} in the authority hierarchy."
        elif winner_idx == 2:
            winner = jur_b
            winning_rule = rule_b
            reason = f"{jur_b} has higher precedence than {jur_a} in the authority hierarchy."
        else:
            winner = "STRICTER_VAL"
            winning_rule = "DEPENDS_ON_VAL"
            reason = "Equal precedence; stricter numerical value should be chosen for safety."

        return {
            "winner_jurisdiction": winner,
            "winning_rule_id": winning_rule,
            "precedence_logic": reason
        }
