import uuid
from typing import List, Dict, Any, Optional
from src.reasoning.feedback.models.feedback_model import FeedbackModel
from src.reasoning.feedback.storage.feedback_store import FeedbackStore
from src.reasoning.feedback.engine.recommendation_scorer import RecommendationScorer
from src.reasoning.feedback.engine.correction_engine import CorrectionEngine
from src.reasoning.feedback.engine.confidence_refiner import ConfidenceRefiner
from src.reasoning.feedback.engine.optimization_engine import OptimizationEngine

class FeedbackEngine:
    """
    Main orchestrator for self-improving architectural feedback intelligence.
    """
    def __init__(self, store: Optional[FeedbackStore] = None):
        self.store = store or FeedbackStore()
        self.scorer = RecommendationScorer(self.store)
        self.correction_engine = CorrectionEngine(self.store)
        self.confidence_refiner = ConfidenceRefiner(self.store)
        self.optimization_engine = OptimizationEngine(self.store)

    def record_outcome(self, 
                       project_id: str, 
                       issue_type: str, 
                       action: str, 
                       outcome: str,
                       recommendation_id: Optional[str] = None,
                       human_override: bool = False,
                       alternative_action: Optional[str] = None) -> FeedbackModel:
        """Records a reasoning outcome for future improvement."""
        entry = FeedbackModel(
            feedback_id=str(uuid.uuid4()),
            project_id=project_id,
            issue_type=issue_type,
            recommendation_id=recommendation_id,
            action_taken=action,
            human_override=human_override,
            alternative_action=alternative_action,
            outcome=outcome
        )
        self.store.add_feedback(entry)
        return entry

    def get_improvement_stats(self) -> Dict[str, Any]:
        """Returns consolidated metrics for the feedback system."""
        all_feedback = self.store.list_all()
        return {
            "total_outcomes_tracked": len(all_feedback),
            "success_rate": self._calculate_overall_success(all_feedback),
            "override_frequency": len([e for e in all_feedback if e.human_override]) / len(all_feedback) if all_feedback else 0,
            "top_recommendations": self.scorer.get_all_stats(),
            "correction_patterns": self.correction_engine.analyze_overrides()
        }

    def _calculate_overall_success(self, feedback: List[FeedbackModel]) -> float:
        if not feedback: return 0.0
        successes = len([e for e in feedback if e.outcome == "SUCCESS"])
        return round(successes / len(feedback), 2)
