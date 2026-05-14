import pytest
from src.compliance.realtime.recommendation_engine import ComplianceRecommendationEngine
from src.compliance.realtime.compliance_models import ComplianceViolation

@pytest.fixture
def engine():
    return ComplianceRecommendationEngine()

def test_specific_recommendations(engine):
    v = ComplianceViolation(
        violation_id="V1", session_id="S1", rule_id="corridor_width_residential", 
        severity="HIGH", message="Too narrow", affected_elements=["C1"], 
        measured_value=850, required_value=1000, citation="NBC", recommendation="Rec"
    )
    
    recs = engine.generate_recommendations([v])
    assert len(recs) == 1
    assert recs[0]["action"] == "WIDEN_CORRIDOR"
    assert "850mm" in recs[0]["description"]

def test_generic_recommendation(engine):
    v = ComplianceViolation(
        violation_id="V1", session_id="S1", rule_id="unknown_rule", 
        severity="LOW", message="Invalid", affected_elements=["E1"], 
        measured_value=0, required_value=1, citation="NBC", recommendation="Manual fix"
    )
    
    recs = engine.generate_recommendations([v])
    assert recs[0]["action"] == "ADJUST_GEOMETRY"
    assert recs[0]["description"] == "Manual fix"
