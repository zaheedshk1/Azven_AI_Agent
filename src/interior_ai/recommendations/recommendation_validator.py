from typing import List
from ..models.recommendation_models import InteriorRecommendation, RecommendationCategory

class RecommendationValidator:
    """
    Validates recommendations to prevent logical conflicts.
    """
    
    def validate(self, recommendations: List[InteriorRecommendation]) -> List[InteriorRecommendation]:
        valid_recs = []
        # Simple conflict resolution: if two recommendations target the same item with opposite goals
        # In this symbolic version, we just ensure no duplicate titles
        seen_titles = set()
        for rec in recommendations:
            if rec.title not in seen_titles:
                valid_recs.append(rec)
                seen_titles.add(rec.title)
        
        return valid_recs
