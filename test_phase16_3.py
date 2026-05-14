import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.reasoning.conflicts.engine.conflict_engine import ConflictEngine
from src.reasoning.conflicts.engine.arbitration_engine import ArbitrationEngine
from src.reasoning.conflicts.engine.compromise_engine import CompromiseEngine

client = TestClient(app)

@pytest.fixture
def conflict_engine():
    return ConflictEngine()

def test_rule_conflict_resolution(conflict_engine):
    """Verify that jurisdiction overrides work in rule conflicts."""
    rule_a = {"rule_id": "NBC_1", "jurisdiction": "NBC"}
    rule_b = {"rule_id": "LOCAL_1", "jurisdiction": "LOCAL"}
    
    res = conflict_engine.resolve_rule_conflict(rule_a, rule_b)
    assert res.winner == "LOCAL_1"
    assert "higher precedence" in res.precedence_reason

def test_priority_arbitration():
    """Verify priority arbitration hierarchy."""
    engine = ArbitrationEngine()
    priorities = ["COST", "LIFE_SAFETY", "USABLE_AREA"]
    res = engine.arbitrate(priorities)
    
    assert res.winning_priority == "LIFE_SAFETY"
    assert res.confidence == 0.95

def test_spatial_tradeoff_resolution(conflict_engine):
    """Verify spatial tradeoff resolution with safety priority."""
    # Corridor width options: 1000mm, 1200mm, 1500mm
    # Priorities: USABLE_AREA vs LIFE_SAFETY
    res = conflict_engine.resolve_tradeoff(
        "corridor_width", 
        [1000, 1200, 1500], 
        ["USABLE_AREA", "LIFE_SAFETY"]
    )
    
    assert res["resolved_value"] == 1500
    assert res["is_safety_driven"] is True

def test_compromise_generation():
    """Verify compromise solution generation."""
    engine = CompromiseEngine()
    res = engine.generate_compromise("Corridor Width", 1000, 1200, "MODERATE")
    
    assert res.compromise_solution["resolved_value"] == 1100
    assert "Balanced" in res.justification

def test_conflict_api_analyze():
    """Verify /conflicts/analyze API."""
    payload = {
        "rule_a": {"rule_id": "NBC_CORR", "jurisdiction": "NBC"},
        "rule_b": {"rule_id": "UDCPR_CORR", "jurisdiction": "UDCPR"}
    }
    response = client.post("/conflicts/analyze", json=payload)
    assert response.status_code == 200
    assert response.json()["resolution"]["winner"] == "UDCPR_CORR"

def test_conflict_api_resolve():
    """Verify /conflicts/resolve API (Tradeoffs)."""
    payload = {
        "parameter": "staircase_width",
        "options": [1200, 1500],
        "priorities": ["EVACUATION", "COST"]
    }
    response = client.post("/conflicts/resolve", json=payload)
    assert response.status_code == 200
    assert response.json()["result"]["resolved_value"] == 1500

def test_system_stability():
    """Confirm existing systems are unaffected."""
    assert client.get("/knowledge/rules").status_code == 200
    assert client.post("/context/analyze", json={"building_type": "mall"}).status_code == 200
