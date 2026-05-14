import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_check_materials_api():
    payload = {
        "mat_a": {"name": "Oak Wood", "id": "W1"},
        "mat_b": {"environment": "HIGH_MOISTURE", "id": "M1"}
    }
    response = client.post("/vendor/compatibility/materials", json=payload)
    assert response.status_code == 200
    assert response.json()["is_compatible"] is False

def test_check_emotional_harmony_api():
    payload = {
        "products": [
            {"material": "Walnut Wood"},
            {"category": "LIGHTING", "temp": "WARM"}
        ],
        "mood": "Cozy"
    }
    response = client.post("/vendor/compatibility/emotional", json=payload)
    assert response.status_code == 200
    assert response.json()["harmony_score"] > 0.8

def test_orchestrate_compatibility_api():
    payload = {
        "products": [{"id": "P1", "weight_kg": 100}],
        "context": {
            "support_capacity_kg": 500,
            "target_mood": "Cozy",
            "budget": 1000,
            "environment": {"type": "GENERAL"}
        }
    }
    response = client.post("/vendor/compatibility/orchestrate", json=payload)
    assert response.status_code == 200
    assert "final_compatibility_score" in response.json()
