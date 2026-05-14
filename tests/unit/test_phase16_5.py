import pytest
from src.reasoning.explainability.engine.explainability_engine import ExplainabilityEngine
from src.reasoning.explainability.models.explanation_model import ExplanationModel
from src.reasoning.explainability.models.trace_model import TraceModel
from src.reasoning.explainability.models.audit_model import AuditLog

@pytest.fixture
def explainability_engine():
    return ExplainabilityEngine()

def test_full_explainability_flow(explainability_engine):
    """Verifies that the engine generates all explainability components correctly."""
    decision_data = {
        "status": "FAIL",
        "reason": "Corridor width (850mm) is below the NBC minimum requirement of 1000mm.",
        "rules": [
            {
                "id": "NBC_CORRIDOR_001",
                "title": "Minimum Corridor Width",
                "description": "Main corridors must be at least 1000mm wide for evacuation.",
                "source": "NBC",
                "min_value": 1000,
                "unit": "mm"
            }
        ],
        "nodes": ["Corridor", "Safety_Requirement"],
        "confidence": 0.95
    }
    
    context = {
        "project_id": "PRJ-001",
        "inputs": {"corridor_width": 850, "occupancy": 50},
        "jurisdiction": "National"
    }
    
    report = explainability_engine.explain_decision(decision_data, context)
    
    # 1. Verify Explanation
    assert "explanation" in report
    assert "FAIL" in report["explanation"]["summary"]
    assert "NBC_CORRIDOR_001" in report["explanation"]["detailed_reasoning"][0]
    
    # 2. Verify Trace
    assert "trace" in report
    assert "INPUT_CORRIDOR_WIDTH" in report["trace"]["decision_chain"]
    assert "RULE_TRIGGERED_NBC_CORRIDOR_001" in report["trace"]["decision_chain"]
    assert "FINAL_DECISION_FAIL" in report["trace"]["decision_chain"]
    
    # 3. Verify Confidence Explanation
    assert "confidence" in report
    assert report["confidence"]["confidence_score"] == 0.95
    assert "CERTAIN" in report["confidence"]["interpretation"]
    
    # 4. Verify Transparency
    assert "transparency" in report
    assert "transparency_report" in report["transparency"]
    assert len(report["transparency"]["transparency_report"]["active_rules"]) == 1
    
    # 5. Verify Visualization
    assert "visualization" in report
    assert report["visualization"]["name"] == "Decision Flow"

def test_audit_logging(explainability_engine):
    """Verifies that decisions are correctly logged in the audit engine."""
    decision_data = {"status": "PASS", "reason": "All good", "rules": [], "nodes": [], "confidence": 0.8}
    context = {"project_id": "PRJ-AUDIT", "inputs": {}}
    
    explainability_engine.explain_decision(decision_data, context)
    
    logs = explainability_engine.auditor.get_audit_trail("PRJ-AUDIT")
    assert len(logs) == 1
    assert logs[0].project_id == "PRJ-AUDIT"
    assert logs[0].action == "VALIDATION_PASS"
    assert logs[0].confidence_score == 0.8

def test_human_readable_generation(explainability_engine):
    """Verifies that technical rules are converted to human-readable text."""
    rule_data = {"source": "NBC", "min_value": 1000, "unit": "mm"}
    explanation = explainability_engine.generator.generate_rule_explanation(
        "RULE_01", "corridor_width", 850, rule_data
    )
    
    assert "below the NBC requirement of 1000mm" in explanation
    assert "may violate safety" in explanation

if __name__ == "__main__":
    pytest.main([__file__])
