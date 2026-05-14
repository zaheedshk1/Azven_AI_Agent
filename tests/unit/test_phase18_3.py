import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_constraints_analyze_pass():
    """Test constraint analysis with no conflicts."""
    payload = {
        "elements": [
            {"id": "R1", "bb": {"x1": 0, "y1": 0, "x2": 4000, "y2": 3000}},
            {"id": "R2", "bb": {"x1": 4000, "y1": 0, "x2": 8000, "y2": 3000}} # Adjacent, not overlapping
        ],
        "relationships": []
    }
    response = client.post("/constraints/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PASS"
    assert len(data["conflicts"]) == 0

def test_constraints_overlap():
    """Test detection of physical overlap between rooms."""
    payload = {
        "elements": [
            {"id": "R1", "bb": {"x1": 0, "y1": 0, "x2": 5000, "y2": 5000}},
            {"id": "R2", "bb": {"x1": 4000, "y1": 4000, "x2": 9000, "y2": 9000}} # 1m x 1m overlap
        ]
    }
    response = client.post("/constraints/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "FAIL"
    assert any(c["type"] == "OVERLAP" for c in data["conflicts"])
    assert any("R1" in c["involved_elements"] for c in data["conflicts"])

def test_constraints_clearance_violation():
    """Test detection of insufficient clearance."""
    payload = {
        "elements": [
            {"id": "TABLE_1", "gap_mm": 500, "req_mm": 900}
        ]
    }
    response = client.post("/constraints/clearance", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert len(data["violations"]) == 1
    assert data["violations"][0]["element_id"] == "TABLE_1"
    assert data["violations"][0]["actual_clearance_mm"] == 500

def test_constraints_zoning_conflict():
    """Test detection of functional zoning violations."""
    payload = {
        "relationships": [
            {"type_a": "BEDROOM", "type_b": "KITCHEN", "relation": "DIRECT_OPENING"}
        ]
    }
    response = client.post("/constraints/zoning", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert len(data["zoning_conflicts"]) == 1
    assert data["zoning_conflicts"][0]["violation_type"] == "PRIVACY_HYGIENE_VIOLATION"

def test_constraints_accessibility_conflict():
    """Test validation of accessibility constraints (turning radius)."""
    payload = {
        "elements": [
            {"id": "T1", "type": "ACCESSIBLE_TOILET", "turning_radius_mm": 1200}
        ]
    }
    response = client.post("/constraints/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert any(a["violation"] == "TURNING_RADIUS" for a in data["accessibility_conflicts"])

def test_constraints_resolution_generation():
    """Test generation of conflict resolutions."""
    payload = {
        "conflicts": [
            {"conflict_id": "C1", "type": "OVERLAP", "involved_elements": ["R1", "R2"], "severity": "HIGH"}
        ],
        "clearances": [
            {"element_id": "E1", "required_clearance_mm": 900, "actual_clearance_mm": 600}
        ]
    }
    response = client.post("/constraints/resolve", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert len(data["resolutions"]) == 2
    assert any(r["action"] == "SHIFT" for r in data["resolutions"])
    assert any(r["action"] == "RESIZE" for r in data["resolutions"])

if __name__ == "__main__":
    print("Running Spatial Constraint Solver Tests...")
    pytest.main([__file__])
