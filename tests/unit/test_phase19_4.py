import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_bim_coordination_full():
    """Test full BIM inter-system coordination analysis."""
    payload = {
        "ifc_data": {
            "project_id": "COORD_001",
            "entities": [
                {"global_id": "DUCT_1", "ifc_type": "IfcDuctSegment", "properties": {"elevation_m": 2.8, "ceiling_clearance_mm": 300}},
                {"global_id": "BEAM_1", "ifc_type": "IfcBeam", "properties": {"elevation_m": 2.8}},
                {"global_id": "COL_1", "ifc_type": "IfcColumn", "properties": {"is_blocking_corridor": True}},
                {"global_id": "ELEC_1", "ifc_type": "IfcElectricAppliance", "properties": {"is_in_wet_zone": True, "is_blocking_egress": True}},
                {"global_id": "RAMP_1", "ifc_type": "IfcRamp", "properties": {"is_obstructed": True}},
                {"global_id": "EXIT_1", "ifc_type": "IfcDoor", "properties": {"is_emergency_exit": True, "is_blocked": True}},
                {"global_id": "S1", "ifc_type": "IfcSpace", "name": "Toilet", "properties": {"is_misaligned": True, "floor_number": 1}}
            ],
            "relationships": []
        }
    }
    response = client.post("/bim/coordination/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    
    # Check Clashes
    clashes = data["clashes"]
    assert any(c["type"] == "HARD_CLASH" and "DUCT_1" in c["elements"] for c in clashes)
    assert any(c["type"] == "FUNCTIONAL_CLASH" and "COL_1" in c["elements"] for c in clashes)
    
    # Check System Conflicts
    conflicts = data["system_conflicts"]
    assert any("ELECTRICAL" in c["involved_systems"] and "PLUMBING" in c["involved_systems"] for c in conflicts)
    assert any("ACCESSIBILITY" in c["involved_systems"] for c in conflicts)
    assert any("FIRE_SAFETY" in c["involved_systems"] for c in conflicts)
    assert any(c["violation_type"] == "EGRESS_PATH_CONFLICT" for c in conflicts)
    
    # Check Vertical Routing
    routing = data["vertical_routing"]
    assert any(r["system"] == "PLUMBING" and r["status"] == "MISALIGNED" for r in routing)

    # Check Recommendations
    assert len(data["recommendations"]) > 0

def test_bim_coordination_status():
    """Test coordination engine status."""
    response = client.get("/bim/coordination/status")
    assert response.status_code == 200
    assert "Active" in response.json()["status"]

if __name__ == "__main__":
    pytest.main([__file__])
