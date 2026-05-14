import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_spatial_analyze_pass():
    """Test full spatial analysis with a simple closed rectangle."""
    payload = {
        "rooms": [
            {
                "id": "R1",
                "points": [(0, 0), (4000, 0), (4000, 3000), (0, 3000), (0, 0)], # 4m x 3m
                "boundaries": ["B1", "B2", "B3", "B4"]
            }
        ]
    }
    response = client.post("/spatial/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PASS"
    assert data["room_data"][0]["area_sqm"] == 12.0
    assert data["room_data"][0]["is_closed"] is True
    assert data["room_data"][0]["is_convex"] is True

def test_spatial_invalid_closure():
    """Test detection of an open wall loop."""
    payload = {
        "rooms": [
            {
                "id": "R1",
                "points": [(0, 0), (4000, 0), (4000, 3000), (0, 3000)] # Missing closing point
            }
        ]
    }
    response = client.post("/spatial/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "FAIL"
    assert any(w["warning_type"] == "INVALID_CLOSURE" for w in data["warnings"])

def test_spatial_narrow_room():
    """Test detection of extremely narrow geometry."""
    payload = {
        "rooms": [
            {
                "id": "R1",
                "points": [(0, 0), (5000, 0), (5000, 1500), (0, 1500), (0, 0)] # 5m x 1.5m
            }
        ]
    }
    response = client.post("/spatial/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert any(w["warning_type"] == "NARROW_SPACE" for w in data["warnings"])

def test_spatial_topology_adjacency():
    """Test spatial topology and adjacency graph logic."""
    payload = {
        "rooms": [
            {"id": "R1", "boundaries": ["B1", "B2"]},
            {"id": "R2", "boundaries": ["B2", "B3"]}
        ]
    }
    response = client.post("/spatial/topology", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert len(data["topology"]) == 1
    assert data["topology"][0]["room_a"] == "R1"
    assert data["topology"][0]["room_b"] == "R2"

def test_spatial_complex_shape():
    """Test detection of concave shapes."""
    payload = {
        "rooms": [
            {
                "id": "R1",
                "points": [(0, 0), (4000, 0), (4000, 4000), (2000, 2000), (0, 4000), (0, 0)] # L-shaped / Concave
            }
        ]
    }
    response = client.post("/spatial/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["room_data"][0]["is_convex"] is False
    assert any(w["warning_type"] == "COMPLEX_SHAPE" for w in data["warnings"])

if __name__ == "__main__":
    print("Running Spatial Geometry Engine Tests...")
    pytest.main([__file__])
