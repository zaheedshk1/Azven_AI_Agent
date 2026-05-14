import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_generate_recommendation_api():
    payload = {
        "client_data": {
            "client_id": "api_test_user",
            "lifestyle": ["work_from_home"],
            "budget_tier": "LUXURY"
        },
        "spatial_data": {
            "rooms": ["Living", "Bedroom"],
            "open_layout": True
        }
    }
    response = client.post("/client/recommendation/generate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["client_id"] == "api_test_user"
    assert len(data["recommendations"]) > 0
    assert "scores" in data

def test_recommendation_summary_api():
    payload = {
        "client_data": {
            "client_id": "summary_user",
            "lifestyle": ["social"],
            "budget_tier": "PREMIUM"
        },
        "spatial_data": {}
    }
    response = client.post("/client/recommendation/summary", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["client_id"] == "summary_user"
    assert "count" in data
    assert "top_priority" in data
