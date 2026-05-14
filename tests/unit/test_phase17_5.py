import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_simulation_full_pass():
    """Test full planning simulation with standard parameters."""
    payload = {
        "occupancy": {
            "base_occupancy": 100,
            "growth_factor": 0.2,
            "total_exit_width_mm": 2000
        },
        "evacuation": {
            "total_occupants": 120,
            "stairs": [{"id": "S1", "capacity": 150, "is_open": True}]
        },
        "circulation": {
            "visitor_load": 50,
            "corridor_width_mm": 1500,
            "lift_capacity_persons": 15
        },
        "zoning": {
            "original_zoning": "RESIDENTIAL",
            "target_zoning": "RESIDENTIAL"
        },
        "accessibility": {
            "has_lift": True,
            "lift_active": True,
            "floor_level": 2
        }
    }
    response = client.post("/simulation/full", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "summary" in data
    assert data["summary"]["risk_level"] == "LOW"
    assert data["summary"]["overall_score"] > 0.8

def test_simulation_occupancy_stress():
    """Test occupancy stress simulator."""
    payload = {
        "base_occupancy": 500,
        "growth_factor": 0.5, # 750 persons
        "total_exit_width_mm": 2000
    }
    response = client.post("/simulation/occupancy", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] == "CRITICAL"
    assert data["capacity_ratio"] < 0.5

def test_simulation_evacuation_failure():
    """Test evacuation simulator with blocked stairs."""
    payload = {
        "total_occupants": 200,
        "stairs": [
            {"id": "S1", "capacity": 100, "is_open": True},
            {"id": "S2", "capacity": 100, "is_open": False}
        ]
    }
    response = client.post("/simulation/evacuation", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] == "CRITICAL"
    assert data["uncovered_occupants"] == 100
def test_simulation_zoning_conflict():
    """Test zoning modification simulation with conflict."""
    payload = {
        "original_zoning": "RESIDENTIAL",
        "target_zoning": "INDUSTRIAL"
    }
    response = client.post("/simulation/zoning", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["conflict_level"] == "CRITICAL"
    assert data["is_stable"] is False

def test_simulation_accessibility_risk():
    """Test accessibility simulation with lift failure."""
    payload = {
        "floor_level": 5,
        "lift_active": False,
        "ramp_active": False
    }
    response = client.post("/simulation/accessibility", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] == "HIGH"
    assert data["accessibility_status"] == "CRITICAL_ACCESSIBILITY_FAILURE"

def test_simulation_compare():
    """Test scenario comparison intelligence."""
    payload = {
        "baseline": {"overall_risk": 0.2, "safety_score": 0.8, "efficiency": 0.7},
        "modified": {"overall_risk": 0.6, "safety_score": 0.4, "efficiency": 0.5}
    }
    response = client.post("/simulation/compare", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["risk_delta"] > 0.3
    assert data["resilience_ranking"] == "DEGRADED"

if __name__ == "__main__":
    print("Running Scenario Simulation Engine Tests...")
    pytest.main([__file__])
