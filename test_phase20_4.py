import pytest
from src.memory.engine.memory_orchestrator import MemoryOrchestrator
from src.memory.models.memory_models import MemoryCategory, MemoryPriority, MemoryQuery

@pytest.fixture
def orchestrator():
    orch = MemoryOrchestrator()
    # Clear test data if needed (simulation)
    return orch

def test_persistent_project_memory(orchestrator):
    project_id = "PRJ_TEST_001"
    record = orchestrator.project_engine.store_project_event(
        project_id, "ROOM_ADDED", {"room_name": "Living Room", "area": 25.0}
    )
    
    assert record.project_id == project_id
    assert record.category == MemoryCategory.PROJECT
    
    history = orchestrator.project_engine.get_project_history(project_id)
    assert len(history) >= 1
    assert history[-1].data["event_type"] == "ROOM_ADDED"

def test_workflow_memory(orchestrator):
    project_id = "PRJ_TEST_001"
    workflow_id = "WF_TEST_001"
    orchestrator.workflow_engine.store_workflow_event(
        project_id, workflow_id, "TASK_COMPLETED", {"task": "GEOMETRY_ANALYSIS"}
    )
    
    events = orchestrator.workflow_engine.get_workflow_history(workflow_id)
    assert len(events) >= 1
    assert events[0].workflow_id == workflow_id

def test_bim_semantic_memory(orchestrator):
    project_id = "PRJ_TEST_001"
    orchestrator.bim_engine.store_bim_relationship(
        project_id, "CONNECTED_TO", "Room_A", "Corridor_B"
    )
    
    records = orchestrator.base_engine.get_records(MemoryCategory.BIM)
    assert any(r.data["relationship_type"] == "CONNECTED_TO" for r in records if r.project_id == project_id)

def test_compliance_memory(orchestrator):
    project_id = "PRJ_TEST_001"
    orchestrator.compliance_engine.store_compliance_outcome(
        project_id, "NBC_CORRIDOR_WIDTH", "FAIL", {"actual": 900, "required": 1000}
    )
    
    records = orchestrator.base_engine.get_records(MemoryCategory.COMPLIANCE)
    assert any(r.data["rule_id"] == "NBC_CORRIDOR_WIDTH" for r in records if r.project_id == project_id)

def test_memory_querying(orchestrator):
    project_id = "PRJ_QUERY_001"
    orchestrator.store(project_id, MemoryCategory.COMPLIANCE, {"issue": "fire hazard"}, priority=MemoryPriority.CRITICAL)
    orchestrator.store(project_id, MemoryCategory.PROJECT, {"note": "initial sketch"})
    
    # Query for CRITICAL records in this project
    query = MemoryQuery(project_id=project_id, priority=MemoryPriority.CRITICAL)
    result = orchestrator.query(query)
    
    assert result.total_found >= 1
    assert all(r.priority == MemoryPriority.CRITICAL for r in result.records)

def test_snapshot_generation(orchestrator):
    project_id = "PRJ_SNAP_001"
    orchestrator.store(project_id, MemoryCategory.BIM, {"element": "Wall_1"})
    
    snapshot = orchestrator.create_snapshot(project_id)
    assert snapshot.project_id == project_id
    assert "BIM" in snapshot.state
    assert len(snapshot.state["BIM"]) >= 1

def test_memory_validation(orchestrator):
    # Create an orphan workflow reference
    orchestrator.store("PRJ_VAL", MemoryCategory.PROJECT, {"data": "test"}, workflow_id="NON_EXISTENT_WF")
    
    validation = orchestrator.validate()
    # It should detect the broken reference if no WORKFLOW records exist with that ID
    assert validation.is_valid is False
    assert any("Broken workflow reference" in e for e in validation.errors)

if __name__ == "__main__":
    # Manual check
    orch = MemoryOrchestrator()
    orch.store("PRJ_DEMO", MemoryCategory.PROJECT, {"msg": "Starting Demo"})
    print(orch.get_status())
