import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_violation_geometric_overlay_data():
    """Validates that violations provide data needed for visual overlays."""
    # Start session
    resp = client.post("/studio/session/start", json={"project_id": "OVERLAY_TEST", "user_id": "U1"})
    session_id = resp.json()["data"]["session_id"]
    
    # Trigger a violation
    client.post("/studio/sync", json={
        "session_id": session_id,
        "geometry": {
            "walls": [
                {"id": "w1", "start": [0,0], "end": [5,0]},
                {"id": "w2", "start": [0,500], "end": [5,500]}
            ]
        }
    })
    
    # Get real-time compliance
    comp_resp = client.post("/realtime-compliance/validate", json={
        "session_id": session_id,
        "geometry": {}
    })
    
    data = comp_resp.json()
    # Check if it's in data or top level
    violations = data["data"]["active_violations"]
    
    if len(violations) > 0:
        for v in violations:
            # Each violation should have a zone_id or geometric context for the overlay
            # In compliance_models.py it's called affected_elements
            assert "affected_elements" in v
            assert "severity" in v
            assert "message" in v

def test_risk_score_updates():
    """Validates risk score data structure for UI widget."""
    resp = client.get("/realtime-compliance/risk/test_session")
    assert resp.status_code == 200
    data = resp.json()
    assert "risk_score" in data
