import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_bim_semantic_analyze():
    """Test full architectural semantic building interpretation."""
    payload = {
        "project_id": "SEM_001",
        "entities": [
            {"global_id": "W1", "ifc_type": "IfcWall", "name": "Facade", "properties": {"is_external": True, "is_load_bearing": True}},
            {"global_id": "D1", "ifc_type": "IfcDoor", "name": "Exit", "properties": {"is_emergency_exit": True}},
            {"global_id": "S1", "ifc_type": "IfcSpace", "name": "Master Bedroom", "properties": {"area_sqm": 18, "has_window": True}},
            {"global_id": "S2", "ifc_type": "IfcSpace", "name": "Internal Corridor", "properties": {"area_sqm": 8}},
            {"global_id": "ST1", "ifc_type": "IfcStair", "name": "Stair 1", "properties": {}}
        ],
        "relationships": [
            {"rel_type": "CONTAINS", "relating_id": "W1", "related_id": "D1"},
            {"rel_type": "BOUNDS", "relating_id": "S1", "related_id": "W1"}
        ]
    }
    response = client.post("/bim/semantic/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    
    # Check Wall Classification
    walls = data["walls"]
    assert any(w["global_id"] == "W1" and w["classification"]["sub_category"] == "LOAD_BEARING_FACADE" for w in walls)
    
    # Check Door Classification
    doors = data["doors"]
    assert any(d["global_id"] == "D1" and d["is_emergency_exit"] for d in doors)
    
    # Check Space Interpretation
    spaces = data["spaces"]
    assert any(s["global_id"] == "S1" and s["function"] == "BEDROOM" and s["zone"] == "PRIVATE" for s in spaces)
    assert any(s["global_id"] == "S2" and s["function"] == "CORRIDOR" and s["zone"] == "CIRCULATION" for s in spaces)
    
    # Check Circulation
    paths = data["circulation_paths"]
    assert any(p["type"] == "HORIZONTAL" and "S2" in p["elements"] for p in paths)
    assert any(p["type"] == "VERTICAL" and "ST1" in p["elements"] for p in paths)
    
    # Check Zones
    zones = data["zones"]
    assert any(z["type"] == "PRIVATE" and "S1" in z["spaces"] for z in zones)

    # Check Semantic Relationships
    rels = data["relationships"]
    assert any(r["type"] == "DOOR_PROVIDES_ACCESS" and r["source_id"] == "D1" for r in rels)

def test_bim_semantic_validation():
    """Test semantic validation for inaccessibility and environmental risks."""
    payload = {
        "entities": [
            {"global_id": "S_DARK", "ifc_type": "IfcSpace", "name": "Dark Bedroom", "properties": {"area_sqm": 12, "has_window": False}},
            {"global_id": "S_ISOLATED", "ifc_type": "IfcSpace", "name": "Isolated Room", "properties": {"area_sqm": 15}}
        ],
        "relationships": []
    }
    response = client.post("/bim/semantic/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    warnings = data["warnings"]
    assert any("no natural light access" in w.lower() for w in warnings)
    assert any("no detected access points" in w.lower() for w in warnings)

if __name__ == "__main__":
    pytest.main([__file__])
