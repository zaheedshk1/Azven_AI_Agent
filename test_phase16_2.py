import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.reasoning.context.engine.context_engine import ContextEngine
from src.reasoning.context.engine.building_classifier import BuildingClassifier
from src.reasoning.context.engine.tradeoff_engine import TradeoffEngine

client = TestClient(app)

@pytest.fixture
def context_engine():
    return ContextEngine()

def test_building_classification():
    """Verify that building types are correctly classified."""
    classifier = BuildingClassifier()
    res = classifier.classify("hospital")
    assert res.risk_level == "HIGH"
    assert res.evacuation_priority == "CRITICAL"
    
    res_res = classifier.classify("residential")
    assert res_res.risk_level == "LOW"
    assert res_res.evacuation_priority == "STANDARD"

def test_occupancy_reasoning(context_engine):
    """Verify occupancy impact reasoning."""
    context = context_engine.classifier.classify("hospital")
    res = context_engine.occupancy_reasoner.reason_occupancy(50, context)
    
    # Even with low occupancy, hospital should have high evacuation impact
    assert res["evacuation_impact"] == "CRITICAL"
    assert any("High-risk building type" in r for r in res["reasoning"])

def test_tradeoff_evaluation():
    """Verify architectural tradeoff analysis."""
    engine = TradeoffEngine()
    res = engine.evaluate_tradeoffs({"corridor_width": 1500, "fire_doors": True})
    
    assert res.net_score > 0
    assert any(t.category == "Circulation vs Space" for t in res.tradeoffs)
    assert any(t.category == "Safety vs Cost" for t in res.tradeoffs)

def test_context_api_analyze():
    """Verify the /context/analyze endpoint."""
    payload = {
        "building_type": "hospital",
        "occupancy": 300,
        "jurisdiction": "NBC"
    }
    response = client.post("/context/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["context"]["risk_level"] == "HIGH"
    assert len(data["recommendations"]) > 0

def test_context_api_tradeoffs():
    """Verify the /context/tradeoffs endpoint."""
    payload = {"corridor_width": 1500, "fire_doors": True}
    response = client.post("/context/tradeoffs", json=payload)
    assert response.status_code == 200
    assert "tradeoffs" in response.json()
    assert response.json()["tradeoffs"]["net_score"] == 1.0

def test_system_stability():
    """Confirm existing systems are unaffected."""
    assert client.get("/knowledge/rules").status_code == 200
    assert client.get("/reasoning/analyze").status_code == 405 # GET not allowed, proves route exists
