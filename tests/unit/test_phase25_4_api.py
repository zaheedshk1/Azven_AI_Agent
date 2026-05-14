import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_analyze_api():
    payload = {
        "profile": {
            "family": {"total_count": 4, "has_elderly": True},
            "privacy_preference": "HIGH"
        },
        "intent": {
            "primary_intent": "LUXURY_LIVING",
            "secondary_intents": ["SOCIAL"]
        },
        "activities": {
            "activities": ["COOKING_INTENSIVE"]
        }
    }
    response = client.post("/client/spatial/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "room_requirements" in data
    assert "transition_spaces" in data
    assert "workflows" in data
    assert "traces" in data

def test_zoning_api():
    payload = {
        "profile": {"privacy_preference": "HIGH"},
        "intents": ["SOCIAL"]
    }
    response = client.post("/client/spatial/zoning", json=payload)
    assert response.status_code == 200
    assert "zones" in response.json()

def test_sizing_api():
    payload = {
        "profile": {"family": {"total_count": 5}},
        "intents": ["PRODUCTIVITY"]
    }
    response = client.post("/client/spatial/sizing", json=payload)
    assert response.status_code == 200
    assert len(response.json()) > 0
