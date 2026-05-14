import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_api_studio_dashboard():
    payload = {
        "session_id": "test_sess",
        "context": {
            "items": [{"id": "ITEM1", "category": "MARBLE"}],
            "location": "MUMBAI",
            "site_status": {"civil_done": True}
        }
    }
    response = client.post("/vendor/studio/dashboard", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "pricing" in data
    assert "workflow" in data
    assert "coordination" in data
    assert data["status"] == "SUCCESS"

def test_api_studio_inventory():
    payload = {
        "session_id": "test_sess",
        "items": ["ITEM1", "ITEM2"]
    }
    response = client.post("/vendor/studio/inventory", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "inventory" in data
    assert "ITEM1" in data["inventory"]

def test_api_studio_recommendations():
    payload = {
        "session_id": "test_sess",
        "context": {}
    }
    response = client.post("/vendor/studio/recommendations", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "recommendations" in data
