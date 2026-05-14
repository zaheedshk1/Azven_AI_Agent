import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_mep_analyze_pass():
    """Test full MEP coordination analysis with valid data."""
    payload = {
        "hvac": {
            "zones": ["Z1", "Z2"],
            "connections": [{"from": "Z1", "to": "Z2"}, {"from": "Z1", "to": "MECH_1"}],
            "mechanical_rooms": ["MECH_1"]
        },
        "plumbing": {
            "wet_areas": [{"id": "T1", "level": 1, "shaft_ref": "S1"}],
            "shafts": ["S1"],
            "drainage_path": ["D1"]
        },
        "electrical": {
            "electrical_rooms": ["E1"],
            "emergency_circuits": [{"id": "C1", "has_backup": True}]
        },
        "shafts": {
            "shaft_data": [{"id": "S1", "services": ["HVAC"], "is_continuous": True}]
        },
        "clashes": {
            "clash_reports": []
        }
    }
    response = client.post("/mep/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PASS"
    assert data["score"] > 0.7
    assert "MEP coordination is symbolically compliant." in data["reasoning"]

def test_mep_hvac_fail():
    """Test HVAC analysis with a disconnected zone."""
    payload = {
        "zones": ["Z1", "Z2"],
        "connections": [], # Disconnected
        "mechanical_rooms": []
    }
    response = client.post("/mep/hvac", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["continuity"] is False
    assert "Z1" in data["dead_zones"]
    assert "Z2" in data["dead_zones"]

def test_mep_plumbing_clash():
    """Test plumbing with a non-existent shaft."""
    payload = {
        "wet_areas": [{"id": "T1", "level": 1, "shaft_ref": "MISSING_S"}],
        "shafts": ["S1"]
    }
    response = client.post("/mep/plumbing", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["shaft_alignment"] is False
    assert any("MISSING_S" in c for c in data["wet_area_conflicts"])

def test_mep_electrical_efficiency():
    """Test electrical with excessive cable length."""
    payload = {
        "cable_paths": [{"id": "P1", "length": 250000}] # 250m
    }
    response = client.post("/mep/electrical", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["path_efficiency"] < 0.5
    assert any("Excessive cable routing" in c for c in data["service_conflicts"])

def test_mep_orchestrator_critical():
    """Test full analysis with critical failure (no emergency power)."""
    payload = {
        "electrical": {
            "emergency_circuits": [{"id": "C1", "has_backup": False}]
        }
    }
    response = client.post("/mep/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "CRITICAL"
    assert any("emergency power routing is incomplete" in r for r in data["reasoning"])

if __name__ == "__main__":
    print("Running MEP Coordination Agent Tests...")
    pytest.main([__file__])
