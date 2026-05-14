import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_api_master_orchestrate():
    payload = {
        "session_id": "master_sess",
        "context": {
            "items": [{"id": "I1", "category": "MARBLE"}],
            "total_budget": 1200000
        }
    }
    response = client.post("/vendor/orchestration/orchestrate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    assert "master_trace" in data

def test_api_budget_propagate():
    payload = {
        "session_id": "master_sess",
        "total_budget": 2000000,
        "allocations": {"design": 200000}
    }
    response = client.post("/vendor/orchestration/budget-propagate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["total_budget"] == 2000000

def test_api_material_sync():
    payload = {
        "session_id": "master_sess",
        "material_id": "MAT_001",
        "updates": {"status": "DISCONTINUED"}
    }
    response = client.post("/vendor/orchestration/material-sync", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["sync_status"] == "SUCCESS"
