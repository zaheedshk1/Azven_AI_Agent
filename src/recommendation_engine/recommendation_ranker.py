from typing import List
from .recommendation_models import ArchitecturalRecommendation

class RecommendationRanker:
    """Ranks recommendations based on priority, impact, and confidence."""
    
    PRIORITY_MAP = {
        "CRITICAL": 1.0,
        "HIGH": 0.8,
        "MEDIUM": 0.5,
        "LOW": 0.2
    }

    def rank_recommendations(self, recommendations: List[ArchitecturalRecommendation]) -> List[ArchitecturalRecommendation]:
        """
        Calculates a final rank_score for each recommendation and sorts them.
        Formula: score = (priority_weight * 0.4) + (impact_sum * 0.4) + (confidence * 0.2)
        """
        for rec in recommendations:
            priority_weight = self.PRIORITY_MAP.get(rec.priority, 0.5)
            
            impact_sum = (
                rec.impact.compliance_gain + 
                rec.impact.circulation_gain + 
                rec.impact.efficiency_gain + 
                rec.impact.risk_reduction
            ) / 4.0 # Normalized
            
            rec.rank_score = (priority_weight * 0.4) + (impact_sum * 0.4) + (rec.confidence_score * 0.2)
            
        # Sort by rank_score descending
        return sorted(recommendations, key=lambda x: x.rank_score, reverse=True)
