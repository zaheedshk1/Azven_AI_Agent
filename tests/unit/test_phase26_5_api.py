import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_api_workflow_analyze():
    payload = {
        "context": {
            "items": [
                {"id": "C1", "category": "CEILING"},
                {"id": "L1", "category": "LIGHTING"}
            ],
            "site_status": {"ceiling_done": False}
        }
    }
    response = client.post("/vendor/workflow/analyze", json=payload["context"])
    assert response.status_code == 200
    data = response.json()
    assert "workflow_analysis" in data
    assert "readiness_reports" in data
    assert "orchestration_trace" in data

def test_api_workflow_dependencies():
    items = [
        {"id": "F1", "category": "FLOORING"},
        {"id": "S1", "category": "FURNITURE"}
    ]
    response = client.post("/vendor/workflow/dependencies", json=items)
    assert response.status_code == 200
    data = response.json()
    assert len(data["dependencies"]) > 0

def test_api_delay_impact():
    payload = {
        "delayed_item_id": "F1",
        "delay_days": 15,
        "items": [
            {"id": "F1", "category": "FLOORING"},
            {"id": "S1", "category": "FURNITURE"}
        ]
    }
    response = client.post("/vendor/workflow/delay-impact", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["impact_count"] == 1
    assert data["impacted_items"][0]["item_id"] == "S1"
