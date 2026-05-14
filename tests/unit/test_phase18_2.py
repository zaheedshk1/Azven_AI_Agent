import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_circulation_analyze_pass():
    """Test full circulation analysis with a compliant layout."""
    payload = {
        "graph": {
            "R1": [{"to": "CORR_1", "dist": 5000}],
            "CORR_1": [{"to": "R1", "dist": 5000}, {"to": "EXIT_1", "dist": 10000}],
            "EXIT_1": [{"to": "CORR_1", "dist": 10000}]
        },
        "node_data": {
            "R1": {"type": "ROOM", "width_mm": 3000, "turning_radius_mm": 1500},
            "CORR_1": {"type": "CORRIDOR", "width_mm": 1200, "turning_radius_mm": 1500},
            "EXIT_1": {"type": "EXIT", "width_mm": 1200}
        },
        "exit_nodes": ["EXIT_1"],
        "total_area": 100.0,
        "circulation_area": 15.0
    }
    response = client.post("/circulation/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PASS"
    assert data["accessibility"]["is_accessible"] is True
    assert data["evacuation"]["exit_reachability"] is True
    assert data["evacuation"]["max_travel_distance_mm"] == 15000 # R1 -> CORR_1 -> EXIT_1

def test_circulation_bottleneck():
    """Test detection of narrow corridor bottleneck."""
    payload = {
        "node_data": {
            "CORR_1": {"type": "CORRIDOR", "width_mm": 800} # Below 1000mm
        }
    }
    response = client.post("/circulation/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert any(b["risk_level"] == "HIGH" for b in data["bottlenecks"])

def test_circulation_dead_end():
    """Test detection of evacuation dead-end."""
    payload = {
        "graph": {
            "R1": [{"to": "R2", "dist": 5000}],
            "R2": [{"to": "R1", "dist": 5000}], # No exit path
            "EXIT_1": []
        },
        "exit_nodes": ["EXIT_1"]
    }
    response = client.post("/circulation/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "R1" in data["metadata"]["dead_ends"]
    assert data["evacuation"]["exit_reachability"] is False

def test_circulation_accessibility_fail():
    """Test accessibility failure due to stairs."""
    payload = {
        "path": ["R1", "STAIR_1", "EXIT_1"],
        "node_data": {
            "R1": {"type": "ROOM", "turning_radius_mm": 1500},
            "STAIR_1": {"type": "STAIRS", "turning_radius_mm": 1500},
            "EXIT_1": {"type": "EXIT"}
        }
    }
    response = client.post("/circulation/accessibility", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["is_accessible"] is False
    assert "STAIRS" in data["route_interrupted_by"]

def test_circulation_travel_distance_warning():
    """Test evacuation warning for excessive travel distance."""
    payload = {
        "graph": {"R1": [{"to": "EXIT_1", "dist": 40000}]}, # 40m
        "exit_nodes": ["EXIT_1"],
        "travel_distances": {"R1": 40000}
    }
    response = client.post("/circulation/evacuation", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert any("exceeds standard 30m limit" in w for w in data["warnings"])

if __name__ == "__main__":
    print("Running Circulation Intelligence Engine Tests...")
    pytest.main([__file__])
