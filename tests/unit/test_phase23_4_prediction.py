import pytest
from src.recommendation_engine.recommendation_orchestrator import RecommendationOrchestrator

@pytest.fixture
def orchestrator():
    return RecommendationOrchestrator()

def test_impact_prediction(orchestrator):
    session_id = "SESS_REC_5"
    topology = [{"id": "CORRIDOR_1", "type": "CIRCULATION", "width": 900}]
    
    report = orchestrator.analyze_design(session_id, {}, topology)
    
    circ_recs = [r for r in report.recommendations if r.category == "CIRCULATION"]
    assert len(circ_recs) > 0
    assert circ_recs[0].impact.circulation_gain > 0
    assert circ_recs[0].impact.compliance_gain > 0
