import pytest
from src.interior_ai.recommendations.recommendation_orchestrator import InteriorRecommendationOrchestrator
from src.interior_ai.models.boq_models import BudgetTier
from .test_phase24_8_helpers import create_mock_room_state

def test_full_recommendation_report():
    orchestrator = InteriorRecommendationOrchestrator()
    room = create_mock_room_state()
    room.metadata["min_path_width_mm"] = 700
    room.metadata["lighting"]["has_cove"] = False
    
    report = orchestrator.generate_full_report(room, BudgetTier.PREMIUM)
    
    assert report.room_id == "ROOM_1"
    assert len(report.recommendations) > 0
    assert report.current_scores.overall_score > 0
    assert report.potential_scores.overall_score >= report.current_scores.overall_score
    
    # Check if critical circulation rec is at the top (due to ranking)
    assert report.recommendations[0].priority in ["CRITICAL", "HIGH"]

def test_impact_prediction():
    orchestrator = InteriorRecommendationOrchestrator()
    room = create_mock_room_state()
    
    report = orchestrator.generate_full_report(room, BudgetTier.ECONOMY)
    
    # If there are recommendations, potential scores should reflect impact
    if report.recommendations:
        for rec in report.recommendations:
            if "luxury" in rec.impact_scores:
                assert report.potential_scores.luxury_score >= report.current_scores.luxury_score
