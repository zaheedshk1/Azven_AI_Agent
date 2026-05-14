import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_financial_analyze_api():
    payload = {
        "client_id": "client_99",
        "total_budget": 6000000,
        "project_area": 1200,
        "preferences": {
            "materials": ["Italian Marble", "Veneer"],
            "items": ["Modular Kitchen", "Smart Lighting"]
        }
    }
    response = client.post("/client/financial/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "profile" in data
    assert "expectations" in data
    assert "trace" in data
    assert data["profile"]["tier"] == "PREMIUM"

def test_financial_profile_api():
    payload = {
        "total_budget": 1000000,
        "project_area": 1000
    }
    response = client.post("/client/financial/profile", json=payload)
    assert response.status_code == 200
    assert response.json()["tier"] == "ECONOMY"

def test_financial_conflicts_api():
    payload = {
        "total_budget": 500000,
        "project_area": 1000,
        "preferences": {"materials": ["Italian Marble"]}
    }
    response = client.post("/client/financial/conflicts", json=payload)
    assert response.status_code == 200
    conflicts = response.json()
    assert len(conflicts) > 0
    assert any(c["category"] == "Budget Overrun" for c in conflicts)
