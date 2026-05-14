import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.reasoning.engine.reasoning_engine import ReasoningEngine
from src.reasoning.engine.dependency_engine import DependencyEngine
from src.reasoning.engine.trace_engine import TraceEngine
from src.reasoning.engine.explanation_engine import ExplanationEngine
from src.reasoning.engine.recommendation_engine import RecommendationEngine
from src.reasoning.engine.confidence_engine import ConfidenceEngine

client = TestClient(app)

@pytest.fixture
def reasoning_engine():
    return ReasoningEngine()

def test_dependency_traversal(reasoning_engine):
    """Verify that rule chains and cause-effect mapping work."""
    # Using a known rule ID from the repository (e.g. NBC_2016_4.2_CORRIDOR)
    rule_id = "NBC_2016_4.2_CORRIDOR"
    chain = reasoning_engine.dependency_engine.get_rule_chain(rule_id)
    assert isinstance(chain, list)
    
    cause_effect = reasoning_engine.dependency_engine.get_cause_effect(rule_id)
    assert "cause" in cause_effect
    assert "effects" in cause_effect

def test_trace_generation(reasoning_engine):
    """Verify that decision traces are correctly generated."""
    input_keys = ["occupancy", "corridor_width"]
    rules = ["RULE_1", "RULE_2"]
    trace = reasoning_engine.trace_engine.generate_trace(input_keys, rules, "FAIL")
    
    assert len(trace.decision_chain) == 5 # 2 inputs + 2 rules + 1 decision
    assert trace.decision_chain[0] == "INPUT_OCCUPANCY"
    assert trace.decision_chain[-1] == "FINAL_FAIL_DECISION"

def test_explanation_generation(reasoning_engine):
    """Verify that human-readable explanations are generated."""
    rules = [{"title": "Rule A", "description": "Desc A"}]
    explanation = reasoning_engine.explanation_engine.generate_explanation(
        "FAIL", "Width too small", rules, {"cause": "X", "effects": ["Y"]}
    )
    
    assert "Validation FAIL" in explanation.summary
    assert any("Rule A" in r for r in explanation.detailed_reasoning)

def test_recommendation_generation(reasoning_engine):
    """Verify that architectural recommendations are generated."""
    rules = [{"rule_id": "R1", "recommendation": "Increase width"}]
    recs = reasoning_engine.recommendation_engine.generate_recommendations({}, rules)
    
    assert recs.total_recommendations >= 1
    assert recs.recommendations[0].action == "Increase width"

def test_confidence_calculation(reasoning_engine):
    """Verify that confidence scores are within valid range."""
    score = reasoning_engine.confidence_engine.calculate_confidence(5, 3, 10)
    assert 0.0 <= score <= 1.0
    assert score > 0.5

def test_reasoning_api_analyze():
    """Verify the /reasoning/analyze endpoint."""
    payload = {
        "input_data": {"occupancy": 150, "width": 900},
        "status": "FAIL",
        "reason": "Insufficient width",
        "rule_id": "NBC_2016_4.2_CORRIDOR"
    }
    response = client.post("/reasoning/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()["data"]
    assert "reasoning" in data
    assert "explanation" in data
    assert "trace" in data

def test_reasoning_api_explain():
    """Verify the /reasoning/explain endpoint."""
    payload = {
        "status": "PASS",
        "reason": "Compliant",
        "rule_id": "NBC_2016_4.2_CORRIDOR"
    }
    response = client.post("/reasoning/explain", json=payload)
    assert response.status_code == 200
    assert "explanation" in response.json()

def test_existing_apis_stability():
    """Confirm that adding reasoning didn't break existing routes."""
    assert client.get("/knowledge/rules").status_code == 200
    assert client.get("/memory/status").status_code == 200
    assert client.get("/graph/nodes").status_code == 200
