import pytest
from src.recommendation_engine.recommendation_orchestrator import RecommendationOrchestrator

@pytest.fixture
def orchestrator():
    return RecommendationOrchestrator()

def test_layout_recommendation(orchestrator):
    session_id = "SESS_REC_1"
    # Room with inefficient proportions (10m x 2.5m = 25sqm, ratio 4:1)
    topology = [
        {"id": "LIVING_ROOM", "type": "ROOM", "width": 2500, "area": 25.0}
    ]
    
    report = orchestrator.analyze_design(session_id, {}, topology)
    
    assert len(report.recommendations) > 0
    layout_recs = [r for r in report.recommendations if r.category == "LAYOUT"]
    assert len(layout_recs) > 0
    assert "Proportions" in layout_recs[0].title
