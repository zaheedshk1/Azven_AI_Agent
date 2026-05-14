import pytest
import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.reasoning.explainability.engine.explainability_engine import ExplainabilityEngine

def test_explainability_engine():
    print("\n[1/3] Testing Explainability Engine...")
    engine = ExplainabilityEngine()
    
    decision_data = {
        "status": "FAIL",
        "reason": "Corridor width is 850mm, below 1000mm requirement.",
        "rules": [{"id": "RULE_001", "description": "Min width 1000mm"}],
        "nodes": ["Safety"],
        "confidence": 0.85
    }
    context = {
        "project_id": "P1",
        "inputs": {"width": 850}
    }
    
    report = engine.explain_decision(decision_data, context)
    
    assert "explanation" in report
    assert "trace" in report
    assert "confidence" in report
    assert report["confidence"]["interpretation"] == "HIGH_CONFIDENCE"
    print("✔ Explainability report generated successfully.")

def test_audit_layer():
    print("\n[2/3] Testing Audit Layer...")
    engine = ExplainabilityEngine()
    
    engine.explain_decision(
        {"status": "PASS", "reason": "OK", "rules": [], "nodes": [], "confidence": 1.0},
        {"project_id": "P2", "inputs": {}}
    )
    
    logs = engine.auditor.get_audit_trail("P2")
    assert len(logs) == 1
    assert logs[0].action == "VALIDATION_PASS"
    print("✔ Audit log recorded and retrieved successfully.")

def test_visualization_structure():
    print("\n[3/3] Testing Visualization Structure...")
    engine = ExplainabilityEngine()
    
    trace = ["START", "INPUT_X", "RULE_Y", "FINAL_PASS"]
    viz = engine.transparency.visualize_reasoning_flow(trace)
    
    assert viz["name"] == "Decision Flow"
    assert len(viz["children"]) == 1
    print("✔ Visualization structure generated successfully.")

if __name__ == "__main__":
    test_explainability_engine()
    test_audit_layer()
    test_visualization_structure()
    print("\n✅ PHASE 16.5: EXPLAINABLE AI LAYER VALIDATED SUCCESSFULLY")
