import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_optimization_analyze():
    """Test full layout optimization analysis."""
    payload = {
        "elements": [
            {"id": "R1", "type": "BEDROOM", "area_sqm": 15, "usable_area_sqm": 10, "zone": "PRIVATE"},
            {"id": "R2", "type": "LIVING", "area_sqm": 30, "usable_area_sqm": 28, "zone": "PUBLIC"},
            {"id": "C1", "type": "CORRIDOR", "area_sqm": 60, "usable_area_sqm": 50}
        ],
        "relationships": [
            {"type_a": "KITCHEN", "type_b": "DINING", "distance_m": 8.0},
            {"type_a": "BEDROOM", "type_b": "LIVING", "relation": "DIRECT_OPENING"}
        ],
        "paths": [
            {"id": "P1", "distance_m": 45, "max_allowed_m": 30, "obstructed": True}
        ]
    }
    response = client.post("/optimization/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    assert "scores" in data
    assert len(data["recommendations"]) > 0
    
    # Verify specific detections
    recs = [r["recommendation_id"] for r in data["recommendations"]]
    assert any("RE_DEAD" in r for r in recs)
    assert "ADJ_001" in recs # Kitchen/Dining distance
    assert "ADJ_002" in recs # Bedroom/Living privacy

def test_optimization_dead_space():
    """Test dead space detection and recommendations."""
    payload = {
        "elements": [
            {"id": "CORR_1", "type": "CORRIDOR", "area_sqm": 100}
        ]
    }
    response = client.post("/optimization/layout", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["dead_space"]["total_wasted_sqm"] > 0
    assert any("dead space pocket" in r["detection"].lower() for r in data["recommendations"])

def test_optimization_circulation():
    """Test circulation bottleneck detection."""
    payload = {
        "paths": [
            {"id": "EXIT_PATH", "distance_m": 10, "obstructed": True}
        ]
    }
    response = client.post("/optimization/circulation", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["circulation_score"]["score"] < 100
    assert any(r["priority"] == "CRITICAL" for r in data["recommendations"])

def test_optimization_accessibility():
    """Test accessibility barrier detection."""
    payload = {
        "elements": [
            {"id": "ENTRANCE", "is_accessible_path": True, "has_steps": True}
        ]
    }
    response = client.post("/optimization/accessibility", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["accessibility_score"]["score"] < 100
    assert any("ramp" in r["recommendation"].lower() for r in data["recommendations"])

if __name__ == "__main__":
    pytest.main([__file__])
