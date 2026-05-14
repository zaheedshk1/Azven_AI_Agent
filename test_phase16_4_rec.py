import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.reasoning.recommendation.engine.recommendation_engine import RecommendationIntelligenceEngine
from src.reasoning.recommendation.engine.safety_engine import SafetyEngine

client = TestClient(app)

@pytest.fixture
def rec_engine():
    return RecommendationIntelligenceEngine()

def test_fix_generation(rec_engine):
    """Verify that deterministic fixes are generated for failures."""
    val_results = [
        {
            "status": "FAIL",
            "reason": "Corridor width too small",
            "parameter": "corridor_width",
            "current_value": 850,
            "target_value": 1000,
            "rule_id": "NBC_4.2",
            "category": "LIFE_SAFETY"
        }
    ]
    res = rec_engine.generate_recommendations("P1", {}, val_results)
    
    assert res.total_count >= 1
    fix = res.recommendations[0]
    assert fix.type == "FIX"
    assert "minimum 1000" in fix.action
    assert fix.safety_priority_level == 1 # LIFE_SAFETY

def test_optimization_suggestions(rec_engine):
    """Verify that optimizations are suggested based on context."""
    context = {"circulation_ratio": 0.4, "travel_distance": 35}
    res = rec_engine.generate_recommendations("P2", context, [])
    
    assert any(r.type == "OPTIMIZATION" for r in res.recommendations)
    assert any("travel distance" in (r.action.lower() + r.reason.lower()) for r in res.recommendations)

def test_recommendation_ranking(rec_engine):
    """Verify that ranking prioritizes safety fixes."""
    val_results = [
        {
            "status": "FAIL", "reason": "Cost high", "parameter": "cost", 
            "current_value": 100, "target_value": 80, "rule_id": "BUDGET", "category": "COST"
        },
        {
            "status": "FAIL", "reason": "Safety fail", "parameter": "width", 
            "current_value": 500, "target_value": 1000, "rule_id": "NBC", "category": "LIFE_SAFETY"
        }
    ]
    res = rec_engine.generate_recommendations("P3", {}, val_results)
    
    # Life Safety should be ranked higher than Cost
    assert res.recommendations[0].safety_priority_level == 1
    assert res.recommendations[1].safety_priority_level == 7

def test_explanation_layer(rec_engine):
    """Verify that human-readable explanations are generated."""
    val_results = [{"status": "FAIL", "reason": "R", "parameter": "P", "current_value": 1, "target_value": 2, "rule_id": "RULE_X"}]
    res = rec_engine.generate_recommendations("P4", {}, val_results)
    
    assert "Recommended action" in res.recommendations[0].explanation
    assert "RULE_X" in res.recommendations[0].explanation

def test_recommendation_api_generate():
    """Verify the /recommendation/generate endpoint."""
    payload = {
        "project_id": "API_P1",
        "context": {"circulation_ratio": 0.5},
        "validation_results": [
            {"status": "FAIL", "reason": "Fail", "parameter": "par", "current_value": 1, "target_value": 2, "rule_id": "R1"}
        ]
    }
    response = client.post("/recommendation/generate", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["data"]["total_count"] > 0

def test_system_stability():
    """Confirm existing reasoning systems remain stable."""
    assert client.get("/knowledge/rules").status_code == 200
    assert client.get("/conflicts/status").status_code == 200
    assert client.get("/feedback/recommendations/stats").status_code == 200
