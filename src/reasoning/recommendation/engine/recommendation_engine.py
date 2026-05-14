import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime
from src.reasoning.recommendation.models.recommendation_model import RecommendationModel, RecommendationItem
from src.reasoning.recommendation.engine.fix_generator import FixGenerator
from src.reasoning.recommendation.engine.safety_engine import SafetyEngine
from src.reasoning.recommendation.engine.optimization_engine import OptimizationEngine
from src.reasoning.recommendation.engine.ranking_engine import RankingEngine
from src.reasoning.recommendation.engine.confidence_engine import ConfidenceEngine
from src.reasoning.recommendation.engine.explanation_engine import ExplanationEngine
from src.reasoning.feedback.engine.feedback_engine import FeedbackEngine

class RecommendationIntelligenceEngine:
    """
    Main orchestrator for generating intelligent architectural recommendations.
    """
    def __init__(self, feedback_engine: Optional[FeedbackEngine] = None):
        self.fix_gen = FixGenerator()
        self.safety_eng = SafetyEngine()
        self.opt_eng = OptimizationEngine()
        self.rank_eng = RankingEngine()
        self.conf_eng = ConfidenceEngine()
        self.expl_eng = ExplanationEngine()
        self.feedback_eng = feedback_engine or FeedbackEngine()

    def generate_recommendations(self, project_id: str, context: Dict[str, Any], validation_results: List[Dict[str, Any]]) -> RecommendationModel:
        items = []

        # 1. Process Validation Failures -> FIXES
        for res in validation_results:
            if res.get("status") == "FAIL":
                fix_data = self.fix_gen.generate_fix(
                    res.get("reason", "Unknown failure"),
                    res.get("parameter", "item"),
                    res.get("current_value"),
                    res.get("target_value"),
                    res.get("rule_id", "GENERIC_CODE")
                )
                
                safety_lvl = self.safety_eng.get_priority_level(res.get("category", "LIFE_SAFETY"))
                # Get historical success from feedback engine
                hist_stats = self.feedback_eng.scorer.get_effectiveness_score(res.get("rule_id", "GENERIC_CODE"))
                hist_success = hist_stats.get("historical_success_rate", 0.0)
                
                conf = self.conf_eng.calculate_confidence("FIX", 1, hist_success)
                
                item_dict = {
                    "recommendation_id": str(uuid.uuid4()),
                    "type": "FIX",
                    "action": fix_data["action"],
                    "reason": fix_data["reason"],
                    "priority": "CRITICAL" if safety_lvl <= 2 else "HIGH",
                    "safety_priority_level": safety_lvl,
                    "confidence_score": conf,
                    "historical_success_rate": hist_success,
                    "rules_triggered": [res.get("rule_id")],
                }
                item_dict["explanation"] = self.expl_eng.explain(item_dict)
                items.append(item_dict)

        # 2. Process Context -> OPTIMIZATIONS
        opts = self.opt_eng.suggest_optimizations(context)
        for opt in opts:
            conf = self.conf_eng.calculate_confidence("OPTIMIZATION", 0, 0.0)
            item_dict = {
                "recommendation_id": opt["optimization_id"],
                "type": "OPTIMIZATION",
                "action": opt["proposed_improvement"],
                "reason": opt["expected_benefit"],
                "priority": "MEDIUM",
                "safety_priority_level": 5,
                "confidence_score": conf,
                "historical_success_rate": 0.0,
                "rules_triggered": [],
            }
            item_dict["explanation"] = self.expl_eng.explain(item_dict)
            items.append(item_dict)

        # 3. Rank Recommendations
        ranked_items = self.rank_eng.rank_recommendations(items)

        return RecommendationModel(
            project_id=project_id,
            recommendations=[RecommendationItem(**i) for i in ranked_items],
            total_count=len(ranked_items)
        )
