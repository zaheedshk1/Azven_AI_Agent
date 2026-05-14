from typing import List, Dict, Any
from ..models.recommendation_models import InteriorDesignScore, InteriorRecommendation

class RecommendationImpactEngine:
    """
    Predicts the impact of specific recommendations on design scores.
    """
    
    def predict_potential_scores(self, current_scores: InteriorDesignScore, recommendations: List[InteriorRecommendation]) -> InteriorDesignScore:
        potential = InteriorDesignScore(**current_scores.dict())
        
        for rec in recommendations:
            impact = rec.impact_scores
            potential.luxury_score = min(100.0, potential.luxury_score + impact.get("luxury", 0))
            potential.comfort_score = min(100.0, potential.comfort_score + impact.get("comfort", 0))
            potential.openness_score = min(100.0, potential.openness_score + impact.get("openness", 0))
            potential.ambience_score = min(100.0, potential.ambience_score + impact.get("ambience", 0))
            potential.circulation_score = min(100.0, potential.circulation_score + impact.get("circulation", 0))
            potential.harmony_score = min(100.0, potential.harmony_score + impact.get("harmony", 0))
            
        # Re-calculate overall
        potential.overall_score = (
            potential.luxury_score + 
            potential.comfort_score + 
            potential.openness_score + 
            potential.ambience_score + 
            potential.circulation_score + 
            potential.harmony_score
        ) / 6.0
        
        return potential
