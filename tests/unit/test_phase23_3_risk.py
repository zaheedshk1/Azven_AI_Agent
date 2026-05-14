import pytest
from src.compliance.realtime.risk_score_engine import RiskScoreEngine
from src.compliance.realtime.compliance_models import ComplianceViolation
from datetime import datetime

@pytest.fixture
def engine():
    return RiskScoreEngine()

def test_room_risk_calculation(engine):
    violations = [
        ComplianceViolation(
            violation_id="V1", session_id="S1", rule_id="R1", severity="HIGH",
            message="Test", affected_elements=["E1"], measured_value=1, required_value=2,
            citation="C1", recommendation="Rec"
        ),
        ComplianceViolation(
            violation_id="V2", session_id="S1", rule_id="R2", severity="LOW",
            message="Test", affected_elements=["E1"], measured_value=1, required_value=2,
            citation="C1", recommendation="Rec"
        )
    ]
    
    rs = engine.calculate_room_score("R1", violations)
    assert rs.violation_count == 2
    assert rs.critical_violations == 1
    assert rs.score > 0.5 # High severity should boost score

def test_overall_project_risk(engine):
    from src.compliance.realtime.compliance_models import RoomRiskScore
    room_scores = [
        RoomRiskScore(room_id="R1", score=0.8, violation_count=5, critical_violations=2),
        RoomRiskScore(room_id="R2", score=0.2, violation_count=1, critical_violations=0)
    ]
    
    overall = engine.calculate_overall_score(room_scores)
    assert overall == 0.5 # Average of 0.8 and 0.2
