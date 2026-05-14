import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_spatial3d_analyze():
    """Test full 2D to 3D symbolic spatial analysis."""
    payload = {
        "elements": [
            {"id": "R1", "type": "ROOM", "area_sqm": 20, "height_m": 2.1, "base_elevation_m": 0.0},
            {"id": "ST_1", "type": "STAIR", "area_sqm": 5, "height_m": 1.8, "base_elevation_m": 0.0, "headroom_m": 1.8}
        ],
        "connections": [
            {"id": "C1", "from_floor": 0, "to_floor": 1, "type": "STAIR", "is_blocked": True}
        ],
        "floors": [
            {"floor_index": 0, "elevation_m": 0.0, "height_m": 3.0, "misaligned_wet_areas": ["TOILET_1"]}
        ]
    }
    response = client.post("/spatial3d/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    
    # Volume analysis
    assert data["volume_analysis"]["total_building_volume_cum"] > 0
    
    # Clearance reports
    clearances = data["clearance_reports"]
    assert any(c["element_id"] == "R1" and c["status"] == "FAIL" for c in clearances) # NBC min 2.4m
    assert any(c["element_id"] == "ST_1" and c["type"] == "HEADROOM" for c in clearances)
    
    # Vertical connectivity
    assert any(vc["connection_id"] == "C1" and vc["status"] == "BROKEN" for vc in data["vertical_connections"])
    
    # Floor stack
    assert len(data["floor_stacks"]) == 1
    assert "TOILET_1" in data["floor_stacks"][0]["misaligned_wet_areas"]

def test_spatial3d_volume():
    """Test targeted volumetric analysis."""
    payload = {
        "elements": [
            {"id": "HALL", "area_sqm": 100, "height_m": 5.0}
        ]
    }
    response = client.post("/spatial3d/volume", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["total_building_volume_cum"] == 500.0
    assert data["room_metrics"][0]["room_id"] == "HALL"

def test_spatial3d_elevation():
    """Test targeted elevation and height profile analysis."""
    payload = {
        "elements": [
            {"id": "ROOF", "base_elevation_m": 12.0, "height_m": 0.5}
        ]
    }
    response = client.post("/spatial3d/elevation", json=payload)
    assert response.status_code == 200
    data = response.json()
    profile = data["height_profiles"][0]
    assert profile["element_id"] == "ROOF"
    assert profile["top_elevation_m"] == 12.5

def test_spatial3d_connectivity():
    """Test targeted vertical connectivity analysis."""
    payload = {
        "connections": [
            {"id": "LIFT_1", "from_floor": 0, "to_floor": 8, "type": "ELEVATOR", "is_limited": True}
        ]
    }
    response = client.post("/spatial3d/connectivity", json=payload)
    assert response.status_code == 200
    data = response.json()
    conn = data["vertical_connections"][0]
    assert conn["connection_id"] == "LIFT_1"
    assert conn["status"] == "PARTIAL"

if __name__ == "__main__":
    pytest.main([__file__])
