import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_bim_validation_full():
    """Test full BIM compliance validation."""
    payload = {
        "ifc_data": {
            "project_id": "BIM_VAL_001",
            "entities": [
                {"global_id": "W1", "ifc_type": "IfcWall", "name": "Facade", "properties": {"is_external": True, "is_load_bearing": True}},
                {"global_id": "D1", "ifc_type": "IfcDoor", "name": "Exit", "properties": {"is_emergency_exit": True, "is_accessible": False}},
                {"global_id": "S1", "ifc_type": "IfcSpace", "name": "Bedroom 1", "properties": {"area_sqm": 8, "has_window": True}},
                {"global_id": "C1", "ifc_type": "IfcSpace", "name": "Main Corridor", "properties": {"area_sqm": 12, "width_mm": 850}}
            ],
            "relationships": [
                {"rel_type": "CONTAINS", "relating_id": "W1", "related_id": "D1"}
            ]
        },
        "occupancy_type": "RESIDENTIAL"
    }
    response = client.post("/bim/validate", json=payload)
    assert response.status_code == 200
    data = response.json()
    
    # Check Compliance Score
    assert "compliance_score" in data
    assert data["status"] == "FAIL" # Due to multiple violations
    
    # Check Specific Violations
    violations = data["violations"]
    # 1. Corridor Width
    assert any(v["rule_id"] == "NBC_CORRIDOR_MIN_WIDTH" for v in violations)
    # 2. Minimum Area
    assert any(v["rule_id"] == "NBC_MIN_HABITABLE_AREA" for v in violations)
    # 3. Accessibility
    assert any(v["rule_id"] == "ADA_MIN_DOOR_WIDTH" for v in violations)
    # 4. Fire Exit Count
    assert any(v["rule_id"] == "NBC_MIN_EXITS" for v in violations)

    # Check Recommendations
    assert len(data["recommendations"]) > 0
    assert any("corridor width" in r["description"].lower() for r in data["recommendations"])

def test_bim_validation_occupancy():
    """Test occupancy load and exit capacity validation."""
    payload = {
        "ifc_data": {
            "entities": [
                {"global_id": "S_LARGE", "ifc_type": "IfcSpace", "name": "Hall", "properties": {"area_sqm": 500}},
                {"global_id": "D_EXIT", "ifc_type": "IfcDoor", "name": "Exit", "properties": {"is_emergency_exit": True}}
            ],
            "relationships": []
        },
        "occupancy_type": "ASSEMBLY"
    }
    response = client.post("/bim/validate", json=payload)
    assert response.status_code == 200
    data = response.json()
    # Assembly: 0.6 sqm/person -> 500/0.6 = 833 persons
    # Capacity req: 833 * 10 = 8330mm
    # Capacity actual: 1 door * 1000 = 1000mm
    assert any(v["rule_id"] == "NBC_EXIT_CAPACITY" for v in data["violations"])

if __name__ == "__main__":
    pytest.main([__file__])
