import pytest
from src.recommendation_engine.recommendation_orchestrator import RecommendationOrchestrator

@pytest.fixture
def orchestrator():
    return RecommendationOrchestrator()

def test_accessibility_recommendation(orchestrator):
    session_id = "SESS_REC_3"
    # Door with narrow clear width
    geometry = {
        "openings": [
            {"id": "D1", "type": "DOOR", "clear_width": 750}
        ]
    }
    
    report = orchestrator.analyze_design(session_id, geometry, [])
    
    acc_recs = [r for r in report.recommendations if r.category == "ACCESSIBILITY"]
    assert len(acc_recs) > 0
    assert "Door Accessibility" in acc_recs[0].title
