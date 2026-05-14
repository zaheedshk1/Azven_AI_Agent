import pytest
import os
import json
from src.knowledge.graph.engine.semantic_engine import SemanticEngine
from src.knowledge.graph.models.node_model import NodeModel
from src.knowledge.graph.models.relationship_model import RelationshipModel
from src.knowledge.graph.utils.graph_validator import GraphValidator

@pytest.fixture
def temp_graph_data(tmp_path):
    data = {
        "nodes": [
            {"node_id": "A", "node_type": "T1", "name": "Node A", "description": "D1", "metadata": {}, "tags": []},
            {"node_id": "B", "node_type": "T2", "name": "Node B", "description": "D2", "metadata": {}, "tags": []},
            {"node_id": "C", "node_type": "T3", "name": "Node C", "description": "D3", "metadata": {}, "tags": []}
        ],
        "relationships": [
            {"relationship_id": "r1", "source_node": "A", "target_node": "B", "relationship_type": "DEPENDS_ON", "description": "A depends on B"},
            {"relationship_id": "r2", "source_node": "B", "target_node": "C", "relationship_type": "AFFECTS", "description": "B affects C"}
        ]
    }
    file_path = tmp_path / "test_graph.json"
    with open(file_path, "w") as f:
        json.dump(data, f)
    return str(file_path)

def test_engine_load(temp_graph_data):
    engine = SemanticEngine(temp_graph_data)
    assert len(engine.nodes) == 3
    assert len(engine.relationships) == 2
    assert engine.get_node("A").name == "Node A"

def test_get_dependencies(temp_graph_data):
    engine = SemanticEngine(temp_graph_data)
    deps = engine.get_dependencies("A")
    assert len(deps) == 1
    assert deps[0].node_id == "B"

def test_get_related(temp_graph_data):
    engine = SemanticEngine(temp_graph_data)
    related = engine.get_related_rules("B")
    # B has outgoing to C and incoming from A
    related_ids = [n.node_id for n in related]
    assert "A" in related_ids
    assert "C" in related_ids

def test_find_path(temp_graph_data):
    engine = SemanticEngine(temp_graph_data)
    paths = engine.find_connection_path("A", "C")
    assert len(paths) == 1
    assert paths[0] == ["A", "B", "C"]

def test_validator_broken_ref(temp_graph_data):
    engine = SemanticEngine(temp_graph_data)
    # Add a broken relationship
    rel = RelationshipModel(
        relationship_id="r3",
        source_node="A",
        target_node="NON_EXISTENT",
        relationship_type="RELATED_TO"
    )
    engine.register_relationship(rel)
    
    validator = GraphValidator(engine)
    errors = validator.validate()
    assert "broken_references" in errors
    assert any("NON_EXISTENT" in err for err in errors["broken_references"])

def test_validator_circular_dep(temp_graph_data):
    engine = SemanticEngine(temp_graph_data)
    # Create cycle: A -> B -> A (both DEPENDS_ON)
    rel = RelationshipModel(
        relationship_id="r_cycle",
        source_node="B",
        target_node="A",
        relationship_type="DEPENDS_ON"
    )
    engine.register_relationship(rel)
    
    validator = GraphValidator(engine)
    errors = validator.validate()
    assert "circular_dependencies" in errors

def test_real_graph_data():
    # Test with the actual data created in Step 4
    engine = SemanticEngine("src/knowledge/data/graph/semantic_graph.json")
    assert len(engine.nodes) >= 10
    assert len(engine.relationships) >= 15
    
    # Test specific architectural relationship
    paths = engine.find_connection_path("OCCUPANCY", "EVACUATION")
    assert len(paths) > 0
    # Paths could be: OCCUPANCY -> FIRE_SAFETY -> EVACUATION
    # or OCCUPANCY -> EXIT_WIDTH -> FIRE_SAFETY -> EVACUATION etc.

def test_api_stability():
    from fastapi.testclient import TestClient
    from src.api.main import app
    
    client = TestClient(app)
    response = client.get("/graph/nodes")
    assert response.status_code == 200
    assert len(response.json()) >= 10
    
    response = client.get("/graph/node/OCCUPANCY")
    assert response.status_code == 200
    assert response.json()["name"] == "Occupancy Type"
    
    response = client.get("/graph/dependencies/FIRE_SAFETY")
    assert response.status_code == 200
    
    response = client.get("/graph/validate")
    assert response.status_code == 200
    assert response.json()["status"] == "valid"

if __name__ == "__main__":
    pytest.main([__file__])
