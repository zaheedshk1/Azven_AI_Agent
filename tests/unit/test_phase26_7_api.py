import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_api_collaboration_orchestrate():
    payload = {
        "session_id": "test_session",
        "context": {
            "items": [{"id": "ITEM1", "category": "LIGHTING"}],
            "site_status": {"ceiling_done": True}
        }
    }
    response = client.post("/vendor/collaboration/orchestrate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    assert "collaboration_trace" in data

def test_api_site_readiness():
    payload = {
        "site_id": "S1",
        "categories": ["FURNITURE"],
        "site_status": {"painting_done": False}
    }
    response = client.post("/vendor/collaboration/site-readiness", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["is_ready"] is False
    assert len(data["blockers"]) > 0

def test_api_escalate():
    payload = {
        "session_id": "sess1",
        "reason": "Import delay",
        "severity": "HIGH",
        "impacted_items": ["I1"]
    }
    response = client.post("/vendor/collaboration/escalate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["severity"] == "HIGH"
    assert data["status"] == "OPEN"
