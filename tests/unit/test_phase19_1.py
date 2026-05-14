import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_bim_parse_full():
    """Test full IFC to BIM semantic processing."""
    payload = {
        "project_id": "PROJ_001",
        "site_name": "Emerald Heights",
        "levels": ["Floor 1", "Floor 2"],
        "entities": [
            {"global_id": "W1", "ifc_type": "IfcWall", "name": "External Wall", "properties": {"thickness_mm": 300, "is_load_bearing": True}},
            {"global_id": "D1", "ifc_type": "IfcDoor", "name": "Main Entrance", "properties": {"width_mm": 1000}},
            {"global_id": "S1", "ifc_type": "IfcSpace", "name": "Living Room", "properties": {"area_sqm": 25, "level": "1"}},
            {"global_id": "ST1", "ifc_type": "IfcStair", "name": "Main Stair", "properties": {"start_level": "1", "end_level": "2"}}
        ],
        "relationships": [
            {"rel_type": "CONTAINS", "relating_id": "W1", "related_id": "D1"},
            {"rel_type": "BOUNDS", "relating_id": "S1", "related_id": "W1"}
        ]
    }
    response = client.post("/bim/parse", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    assert data["entities_count"] == 4
    
    # Check Semantic Mapping
    nodes = data["graph"]["nodes"]
    assert any(n["entity_ref"] == "W1" and n["semantic_type"] == "ENCLOSURE" for n in nodes)
    assert any(n["entity_ref"] == "D1" and n["semantic_type"] == "ACCESS_POINT" for n in nodes)
    assert any("LOAD_BEARING" in n["tags"] for n in nodes if n["entity_ref"] == "W1")

    # Check Relationships
    edges = data["graph"]["edges"]
    assert any(e["relating_id"] == "W1" and e["related_id"] == "D1" for e in edges)

def test_bim_validation_orphans():
    """Test detection of orphan spaces and invalid openings."""
    payload = {
        "entities": [
            {"global_id": "S_ORPHAN", "ifc_type": "IfcSpace", "name": "Floating Room", "properties": {"area_sqm": 10}},
            {"global_id": "D_ORPHAN", "ifc_type": "IfcDoor", "name": "Ghost Door", "properties": {}}
        ],
        "relationships": []
    }
    response = client.post("/bim/parse", json=payload)
    assert response.status_code == 200
    data = response.json()
    warnings = data["warnings"]
    assert any("Orphan Space" in w for w in warnings)
    assert any("Invalid Opening" in w for w in warnings)

def test_bim_entities_targeted():
    """Test targeted entity extraction and typing."""
    payload = {
        "entities": [
            {"global_id": "WALL_1", "ifc_type": "IfcWall", "properties": {"thickness_mm": 200}}
        ]
    }
    response = client.post("/bim/entities", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["entities"][0]["ifc_type"] == "IfcWall"
    assert "thickness_mm" in data["entities"][0]

if __name__ == "__main__":
    pytest.main([__file__])
