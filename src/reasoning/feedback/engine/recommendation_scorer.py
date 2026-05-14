from typing import List, Dict, Any, Optional
from src.reasoning.feedback.storage.feedback_store import FeedbackStore
from src.reasoning.feedback.models.outcome_model import OutcomeModel

class RecommendationScorer:
    """
    Scores architectural recommendations based on historical effectiveness.
    """
    def __init__(self, store: Optional[FeedbackStore] = None):
        self.store = store or FeedbackStore()

    def get_effectiveness_score(self, recommendation_id: str) -> Dict[str, float]:
        feedback = [e for e in self.store.list_all() if e.recommendation_id == recommendation_id]
        
        if not feedback:
            return {
                "effectiveness_score": 0.5, # Neutral for new recs
                "historical_success_rate": 0.0,
                "future_risk_probability": 0.5
            }

        total = len(feedback)
        successes = len([e for e in feedback if e.outcome == "SUCCESS"])
        overrides = len([e for e in feedback if e.human_override])
        
        success_rate = successes / total
        override_rate = overrides / total
        
        # Effectiveness is high success, low override
        effectiveness = (success_rate * 0.7) + ((1 - override_rate) * 0.3)
        
        # Risk is high override rate
        risk = override_rate

        return {
            "effectiveness_score": round(effectiveness, 2),
            "historical_success_rate": round(success_rate, 2),
            "future_risk_probability": round(risk, 2)
        }

    def get_all_stats(self) -> Dict[str, Dict[str, float]]:
        stats = {}
        # Get unique rec IDs
        rec_ids = set(e.recommendation_id for e in self.store.list_all() if e.recommendation_id)
        for rid in rec_ids:
            stats[rid] = self.get_effectiveness_score(rid)
        return stats
