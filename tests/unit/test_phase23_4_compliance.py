import pytest
from src.recommendation_engine.recommendation_orchestrator import RecommendationOrchestrator
from src.compliance.realtime.compliance_models import RealtimeComplianceReport, ComplianceViolation

@pytest.fixture
def orchestrator():
    return RecommendationOrchestrator()

def test_compliance_driven_recommendation(orchestrator):
    session_id = "SESS_REC_2"
    
    # Mock compliance report with a violation
    violation = ComplianceViolation(
        violation_id="V1", session_id=session_id, rule_id="corridor_width_residential",
        severity="HIGH", message="Narrow corridor", affected_elements=["C1"],
        measured_value=800, required_value=1000, citation="NBC", recommendation="Widen"
    )
    report = RealtimeComplianceReport(
        session_id=session_id, overall_risk_score=0.8, 
        active_violations=[violation], room_risk_scores=[]
    )
    
    final_report = orchestrator.analyze_design(session_id, {}, [], compliance_report=report)
    
    assert len(final_report.recommendations) > 0
    comp_recs = [r for r in final_report.recommendations if r.category == "COMPLIANCE"]
    assert len(comp_recs) > 0
    assert comp_recs[0].priority == "HIGH"
