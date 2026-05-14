import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_cost_analyze_pass():
    """Test full cost intelligence analysis within budget."""
    payload = {
        "planning_data": {
            "rooms": [
                {"name": "Living", "area": 30, "perimeter": 22000, "height": 2700, "door_count": 1},
                {"name": "Kitchen", "area": 15, "perimeter": 16000, "height": 2700, "door_count": 1}
            ]
        },
        "material_selections": [
            {"id": "VITRIFIED_TILE", "category": "Flooring"},
            {"id": "CERAMIC", "category": "Wall_Finish"}
        ],
        "budget_limit": 500000,
        "rates": {"Flooring": 2000, "Wall_Finish": 500, "Doors": 10000}
    }
    response = client.post("/cost/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PASS"
    assert data["summary"]["total_cost"] < 500000
    assert len(data["boq"]) > 0

def test_cost_boq_generation():
    """Test standalone BOQ generation."""
    payload = {
        "planning_data": {
            "rooms": [{"name": "Bed", "area": 20, "perimeter": 18000, "height": 2700, "door_count": 1}]
        },
        "rates": {"Flooring": 1000, "Wall_Finish": 200}
    }
    response = client.post("/cost/boq", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "boq" in data
    assert any(item["category"] == "Flooring" for item in data["boq"])

def test_cost_material_luxury():
    """Test material intelligence with luxury items."""
    payload = {
        "material_selections": [
            {"id": "MARBLE", "category": "Flooring"},
            {"id": "VENEER", "category": "Wall_Finish"}
        ]
    }
    response = client.post("/cost/materials", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert any(m["classification"] == "LUXURY" for m in data["materials"])

def test_cost_optimization_suggestions():
    """Test cost optimization recommendations for high-cost items."""
    payload = {
        "material_selections": [{"id": "MARBLE", "category": "Flooring"}],
        "planning_data": {"rooms": [{"area": 100}]},
        "rates": {"Flooring": 10000}
    }
    response = client.post("/cost/optimize", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert len(data["optimizations"]) > 0
    assert any("MARBLE" in o["original_item"] for o in data["optimizations"])

def test_cost_over_budget():
    """Test budget analysis with overrun."""
    payload = {
        "planning_data": {
            "rooms": [{"area": 1000, "perimeter": 130000, "height": 3000}]
        },
        "budget_limit": 100000, # Very low budget
        "rates": {"Flooring": 5000}
    }
    response = client.post("/cost/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "FAIL"
    assert data["analysis"]["status"] == "OVER_BUDGET"
    assert any("over budget" in r for r in data["reasoning"])

if __name__ == "__main__":
    print("Running Cost Intelligence Agent Tests...")
    pytest.main([__file__])
