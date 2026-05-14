from typing import List, Dict, Any
from src.planning.layout.models.layout_score_model import LayoutScoreModel

class ScoringEngine:
    """
    Synthesizes multiple qualitative metrics into a unified layout score.
    """
    
    def calculate_scores(self, metrics: Dict[str, Any]) -> LayoutScoreModel:
        efficiency = metrics.get("efficiency", 0.0)
        flow = metrics.get("flow", 0.0)
        daylight = metrics.get("daylight", 0.0)
        ventilation = metrics.get("ventilation", 0.0)
        
        overall = (efficiency * 0.3) + (flow * 0.3) + (daylight * 0.2) + (ventilation * 0.2)
        
        # Intelligence score based on balance and completeness
        intel_score = 1.0 if overall > 0.8 else overall + 0.1
        
        return LayoutScoreModel(
            intelligence_score=round(intel_score, 2),
            functionality_score=round(flow, 2),
            efficiency_score=round(efficiency, 2),
            daylight_score=round(daylight, 2),
            ventilation_score=round(ventilation, 2),
            overall_score=round(overall, 2),
            confidence_score=0.9, # Static for symbolic engine
            optimization_recommendations=metrics.get("all_recs", [])
        )
