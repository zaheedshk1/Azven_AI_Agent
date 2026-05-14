from typing import List, Dict, Any, Optional
from src.reasoning.feedback.storage.feedback_store import FeedbackStore
from src.reasoning.feedback.engine.recommendation_scorer import RecommendationScorer

class ConfidenceRefiner:
    """
    Refines reasoning confidence scores based on historical feedback performance.
    """
    def __init__(self, store: Optional[FeedbackStore] = None):
        self.store = store or FeedbackStore()
        self.scorer = RecommendationScorer(self.store)

    def refine_confidence(self, base_confidence: float, recommendation_id: Optional[str]) -> float:
        if not recommendation_id:
            return base_confidence
            
        stats = self.scorer.get_effectiveness_score(recommendation_id)
        effectiveness = stats["effectiveness_score"]
        
        # Adjustment factor: weighted towards historical success
        # if effectiveness > 0.5, boost confidence. if < 0.5, reduce it.
        adjustment = (effectiveness - 0.5) * 0.2
        
        refined = base_confidence + adjustment
        return round(max(0.1, min(1.0, refined)), 2)
