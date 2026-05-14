import pytest
from src.design_studio_ai.orchestrator.studio_orchestrator import DesignStudioAIOrchestrator

@pytest.fixture
def orchestrator():
    return DesignStudioAIOrchestrator()

def test_session_lifecycle(orchestrator):
    # 1. Start session
    session = orchestrator.start_studio_session("PROJ_001", "USER_001")
    assert session.session_id is not None
    assert session.status == "ACTIVE"
    
    # 2. Get session info
    info = orchestrator.get_session_info(session.session_id)
    assert info["session"]["project_id"] == "PROJ_001"
    assert info["state"] is None # No geometry synced yet

def test_event_processing_and_sync(orchestrator):
    session = orchestrator.start_studio_session("PROJ_001", "USER_001")
    
    # Mock geometry change (two adjacent rooms)
    geometry = {
        "walls": [
            # Room 1
            ((0, 0), (5000, 0)),
            ((5000, 0), (5000, 5000)),
            ((5000, 5000), (0, 5000)),
            ((0, 5000), (0, 0)),
            # Room 2
            ((5000, 0), (10000, 0)),
            ((10000, 0), (10000, 5000)),
            ((10000, 5000), (5000, 5000))
        ]
    }
    
    event_data = {
        "session_id": session.session_id,
        "event_type": "WALL_MOVE",
        "payload": {"geometry": geometry}
    }
    
    # Process event
    event = orchestrator.process_event(event_data)
    assert event.event_type == "WALL_MOVE"
    
    # Check if state was synchronized
    info = orchestrator.get_session_info(session.session_id)
    assert info["state"] is not None
    assert len(info["state"]["topology"]) > 0 # Should have found a room loop
    assert info["trace_count"] == 1

def test_operation_tracing(orchestrator):
    session = orchestrator.start_studio_session("PROJ_001", "USER_001")
    
    # Trigger multiple events
    for _ in range(3):
        orchestrator.process_event({
            "session_id": session.session_id,
            "event_type": "HEARTBEAT",
            "payload": {}
        })
        
    traces = orchestrator.trace_engine.get_session_traces(session.session_id)
    assert len(traces) == 3
    for t in traces:
        assert t.duration_ms >= 0

def test_full_sync(orchestrator):
    session = orchestrator.start_studio_session("PROJ_001", "USER_001")
    geometry = {"walls": [((0,0), (1000,0))]}
    
    state = orchestrator.sync_full_state(session.session_id, geometry)
    assert state.version == 1
    
    # Sync again
    state2 = orchestrator.sync_full_state(session.session_id, geometry)
    assert state2.version == 2
