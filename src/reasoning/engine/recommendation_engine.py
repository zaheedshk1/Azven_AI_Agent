from typing import List, Dict, Any, Optional
from src.reasoning.models.recommendation_model import RecommendationModel, RecommendationItem

class RecommendationEngine:
    """
    Generates intelligent architectural recommendations based on validation failures.
    """
    def __init__(self):
        pass

    def generate_recommendations(self, 
                                 failed_constraints: Dict[str, Any],
                                 rules_involved: List[Any]) -> RecommendationModel:
        """
        Suggests fixes and optimizations for validation issues.
        """
        items = []
        
        for rule in rules_involved:
            rule_id = getattr(rule, 'rule_id', None) or rule.get('rule_id')
            rec_text = getattr(rule, 'recommendation', None) or rule.get('recommendation', 'Adjust parameters to meet standards.')
            
            # Primary Fix
            items.append(RecommendationItem(
                type="PRIMARY_FIX",
                action=rec_text,
                impact="HIGH",
                reason=f"Required by {rule_id}"
            ))

        # Generic Optimization suggestion
        if failed_constraints:
            items.append(RecommendationItem(
                type="OPTIMIZATION",
                action="Review spatial distribution to reduce localized load.",
                impact="MEDIUM",
                reason="Load optimization can often resolve circulation bottlenecks."
            ))

        return RecommendationModel(
            recommendations=items,
            total_recommendations=len(items)
        )
