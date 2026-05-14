from typing import List, Dict, Any
from .luxury_advisor import LuxuryAdvisor
from .circulation_advisor import CirculationAdvisor
from .mood_advisor import MoodAdvisor
from .budget_advisor import BudgetAdvisor
from .style_advisor import StyleAdvisor
from .space_enhancement_engine import SpaceEnhancementEngine
from .recommendation_ranker import RecommendationRanker
from .recommendation_validator import RecommendationValidator
from ..scoring.luxury_score_engine import LuxuryScoreEngine
from ..scoring.comfort_score_engine import ComfortScoreEngine
from ..scoring.openness_score_engine import OpennessScoreEngine
from ..scoring.ambience_score_engine import AmbienceScoreEngine
from ..scoring.recommendation_impact_engine import RecommendationImpactEngine
from ..models.recommendation_models import RecommendationReport, InteriorDesignScore, InteriorRecommendation
from ..models.interior_models import InteriorRoomState
from ..models.boq_models import BudgetTier

class InteriorRecommendationOrchestrator:
    """
    Master orchestrator for Interior Recommendation Engine.
    Combines all advisors and scoring engines into a unified design advisor.
    """
    
    def __init__(self):
        # Advisors
        self.luxury_advisor = LuxuryAdvisor()
        self.circulation_advisor = CirculationAdvisor()
        self.mood_advisor = MoodAdvisor()
        self.budget_advisor = BudgetAdvisor()
        self.style_advisor = StyleAdvisor()
        self.space_engine = SpaceEnhancementEngine()
        
        # Utilities
        self.ranker = RecommendationRanker()
        self.validator = RecommendationValidator()
        
        # Scoring
        self.luxury_scorer = LuxuryScoreEngine()
        self.comfort_scorer = ComfortScoreEngine()
        self.openness_scorer = OpennessScoreEngine()
        self.ambience_scorer = AmbienceScoreEngine()
        self.impact_engine = RecommendationImpactEngine()

    def generate_full_report(self, room_state: InteriorRoomState, budget_tier: BudgetTier) -> RecommendationReport:
        # 1. Calculate Current Scores
        current_scores = self.calculate_scores(room_state, budget_tier)
        
        # 2. Gather Recommendations from all advisors
        all_recs = []
        all_recs.extend(self.luxury_advisor.generate_recommendations(room_state, budget_tier))
        all_recs.extend(self.circulation_advisor.generate_recommendations(room_state))
        all_recs.extend(self.mood_advisor.generate_recommendations(room_state))
        all_recs.extend(self.budget_advisor.generate_recommendations(room_state, budget_tier))
        all_recs.extend(self.style_advisor.generate_recommendations(room_state))
        all_recs.extend(self.space_engine.analyze_space(room_state))
        
        # 3. Validate and Rank
        valid_recs = self.validator.validate(all_recs)
        ranked_recs = self.ranker.rank_recommendations(valid_recs)
        
        # 4. Predict Potential Scores
        potential_scores = self.impact_engine.predict_potential_scores(current_scores, ranked_recs)
        
        return RecommendationReport(
            room_id=room_state.room_id,
            current_scores=current_scores,
            recommendations=ranked_recs,
            potential_scores=potential_scores
        )

    def calculate_scores(self, room_state: InteriorRoomState, budget_tier: BudgetTier) -> InteriorDesignScore:
        lux = self.luxury_scorer.calculate_score(room_state, budget_tier)
        comf = self.comfort_scorer.calculate_score(room_state)
        open_ = self.openness_scorer.calculate_score(room_state)
        amb = self.ambience_scorer.calculate_score(room_state)
        
        # Mocking circulation and harmony for now as they are often derived
        circ = room_state.metadata.get("min_path_width_mm", 900) / 15.0 # Symbolic
        harm = 80.0 # Default base harmony
        
        overall = (lux + comf + open_ + amb + circ + harm) / 6.0
        
        return InteriorDesignScore(
            luxury_score=lux,
            comfort_score=comf,
            openness_score=open_,
            ambience_score=amb,
            circulation_score=min(100.0, circ),
            harmony_score=harm,
            overall_score=overall
        )
