from typing import List
from ..models.recommendation_models import InteriorRecommendation, RecommendationPriority

class RecommendationRanker:
    """
    Ranks and prioritizes recommendations based on impact and severity.
    """
    
    def rank_recommendations(self, recommendations: List[InteriorRecommendation]) -> List[InteriorRecommendation]:
        # Sort by Priority then by sum of impact scores
        priority_map = {
            RecommendationPriority.CRITICAL: 4,
            RecommendationPriority.HIGH: 3,
            RecommendationPriority.MEDIUM: 2,
            RecommendationPriority.LOW: 1
        }
        
        return sorted(
            recommendations,
            key=lambda x: (priority_map.get(x.priority, 0), sum(x.impact_scores.values())),
            reverse=True
        )
