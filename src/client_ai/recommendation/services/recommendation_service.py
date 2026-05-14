from typing import List, Dict, Any
from datetime import datetime
from ..models.recommendation_models import (
    RecommendationBundle, ClientRecommendation, ClientInsight,
    RecommendationTrace, RecommendationCategory, RecommendationPriority
)
from ..engines.lifestyle_engine import LifestyleRecommendationEngine
from ..engines.space_optimizer import SpaceOptimizationAdvisor
from ..engines.budget_advisor import BudgetAwareAdvisor
from ..engines.emotional_advisor import EmotionalImprovementAdvisor
from ..engines.conflict_resolver import RequirementConflictResolver
from ..scoring.scoring_engine import ClientRecommendationScoringEngine
from ...emotional.models.emotional_models import MoodType

class ClientRecommendationOrchestrator:
    def __init__(self):
        self.lifestyle_engine = LifestyleRecommendationEngine()
        self.space_advisor = SpaceOptimizationAdvisor()
        self.budget_advisor = BudgetAwareAdvisor()
        self.emotional_advisor = EmotionalImprovementAdvisor()
        self.conflict_resolver = RequirementConflictResolver()
        self.scoring_engine = ClientRecommendationScoringEngine()

    def generate_bundle(self, client_data: Dict[str, Any], spatial_data: Dict[str, Any]) -> RecommendationBundle:
        # 1. Gather all raw recommendations
        recs = []
        recs.extend(self.lifestyle_engine.generate_recommendations(client_data))
        recs.extend(self.space_advisor.optimize_space(spatial_data))
        
        mood = client_data.get("mood_intent", MoodType.CALM)
        recs.extend(self.emotional_advisor.enhance_mood(mood))
        
        # 2. Budget filtering and addition
        budget_tier = client_data.get("budget_tier", "MID_RANGE")
        recs = self.budget_advisor.filter_and_suggest(recs, budget_tier)
        
        # 3. Add traces to each recommendation
        for r in recs:
            r.trace = RecommendationTrace(
                logic_chain=[r.reasoning],
                signals=["client_profile_match", "spatial_rule_match"],
                confidence_score=0.85,
                timestamp=datetime.now().isoformat()
            )
            
        # 4. Resolve conflicts
        constraints = {
            "high_privacy_need": client_data.get("privacy_priority", False),
            "budget_tier": budget_tier
        }
        conflicts = self.conflict_resolver.resolve_conflicts(recs, constraints)
        
        # 5. Generate Insights
        insights = [
            ClientInsight(
                category="Lifestyle",
                insight=f"Detected high focus on {', '.join(client_data.get('lifestyle', []))}",
                supporting_data=["Questionnaire Response Q4", "Activity Mapping"]
            )
        ]
        
        # 6. Score bundle
        scores = self.scoring_engine.calculate_scores(recs)
        
        return RecommendationBundle(
            client_id=client_data.get("client_id", "unknown"),
            recommendations=recs,
            conflicts=conflicts,
            insights=insights,
            scores=scores,
            summary=f"Generated {len(recs)} personalized recommendations for {client_data.get('client_id')}."
        )
