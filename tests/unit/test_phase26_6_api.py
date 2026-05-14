import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_api_coordination_orchestrate():
    payload = {
        "session_id": "test_session",
        "context": {
            "items": [{"id": "ITEM1", "vendor_id": "V1"}],
            "luxury_score": 0.8
        }
    }
    response = client.post("/vendor/coordination/orchestrate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    assert "orchestration_trace" in data

def test_api_coordination_synchronize():
    payload = {
        "session_id": "test_session",
        "items": [{"id": "ITEM1"}]
    }
    response = client.post("/vendor/coordination/synchronize", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "sync_trace" in data

def test_api_coordination_consensus():
    payload = {
        "item_id": "ITEM1",
        "feedback": {
            "Architectural": {"score": 0.9},
            "Interior": {"score": 0.9}
        }
    }
    response = client.post("/vendor/coordination/consensus", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["is_approved"] is True
    assert data["consensus_score"] == 0.9
