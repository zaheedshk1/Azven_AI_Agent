import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_studio_trace_retrieval():
    """Validates that operation traces can be retrieved for the console."""
    # Start session
    resp = client.post("/studio/session/start", json={"project_id": "TRACE_TEST", "user_id": "U1"})
    session_id = resp.json()["data"]["session_id"]
    
    # Process an event
    client.post("/studio/event", json={
        "session_id": session_id,
        "event_type": "WALL_MOVE",
        "payload": {"id": "w1", "geometry": {"start": [0,0], "end": [10,0]}}
    })
    
    # Get traces
    trace_resp = client.post("/studio/trace", json={"session_id": session_id})
    assert trace_resp.status_code == 200
    traces = trace_resp.json()["data"]
    
    assert isinstance(traces, list)
    assert len(traces) >= 1
    assert traces[0]["operation"] == "WALL_MOVE"
    assert "duration_ms" in traces[0]

def test_studio_status_endpoint():
    """Validates the overall studio status endpoint."""
    resp = client.get("/studio/status")
    assert resp.status_code == 200
    data = resp.json()
    assert "active_sessions" in data
    assert "version" in data
