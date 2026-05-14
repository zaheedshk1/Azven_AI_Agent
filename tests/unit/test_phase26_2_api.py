import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_recommend_products_api():
    payload = {
        "context": {"style": "MODERN_LUXURY", "budget_tier": "LUXURY"},
        "catalog": [{"id": "P1", "name": "Veneer Bed", "styles": ["MODERN_LUXURY"], "pricing_tier": "LUXURY"}]
    }
    response = client.post("/vendor/recommend/products", json=payload)
    assert response.status_code == 200
    assert "recommendations" in response.json()

def test_recommend_materials_api():
    payload = {"style": "ITALIAN", "budget_tier": "LUXURY", "room_type": "KITCHEN"}
    response = client.post("/vendor/recommend/materials", json=payload)
    assert response.status_code == 200
    assert "recommended_materials" in response.json()

def test_orchestrate_api():
    payload = {
        "context": {"style": "MODERN_LUXURY", "budget_tier": "LUXURY"},
        "catalogs": {"products": [], "vendors": []}
    }
    response = client.post("/vendor/recommend/orchestrate", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "SUCCESS"
