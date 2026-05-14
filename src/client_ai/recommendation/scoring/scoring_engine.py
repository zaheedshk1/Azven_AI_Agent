from typing import List, Dict, Any
from ..models.recommendation_models import ClientRecommendation, ClientRecommendationScore

class ClientRecommendationScoringEngine:
    def __init__(self):
        pass

    def calculate_scores(self, recommendations: List[ClientRecommendation]) -> ClientRecommendationScore:
        """
        Aggregates impact scores into a categorical scoring summary.
        """
        if not recommendations:
            return ClientRecommendationScore(
                overall_usability=0.5, emotional_harmony=0.5,
                budget_alignment=0.5, spatial_efficiency=0.5
            )
            
        usability = [r.impact_score for r in recommendations if "LS" in r.id]
        emotional = [r.impact_score for r in recommendations if "EM" in r.id]
        spatial = [r.impact_score for r in recommendations if "SP" in r.id]
        budget = [r.feasibility_score for r in recommendations]
        
        return ClientRecommendationScore(
            overall_usability=sum(usability)/len(usability) if usability else 0.7,
            emotional_harmony=sum(emotional)/len(emotional) if emotional else 0.7,
            spatial_efficiency=sum(spatial)/len(spatial) if spatial else 0.7,
            budget_alignment=sum(budget)/len(budget) if budget else 0.7
        )
