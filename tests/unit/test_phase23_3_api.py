import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.design_studio_ai.sync.sync_models import SyncUpdate, SyncUpdateType, GeometryDelta

client = TestClient(app)

def test_incremental_compliance_api():
    update_data = {
        "session_id": "API_TEST_1",
        "version": 1,
        "update_type": "INCREMENTAL",
        "deltas": [{"element_id": "BEDROOM_API", "element_type": "ROOM", "action": "ADD"}]
    }
    
    payload = {
        "update": update_data,
        "topology": [{"id": "BEDROOM_API", "type": "ROOM", "elements": ["BEDROOM_API"]}],
        "geometry": {}
    }
    
    response = client.post("/realtime-compliance/incremental", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["data"]["new_violations"]) > 0
    assert data["data"]["current_report"]["overall_risk_score"] > 0

def test_get_project_compliance_api():
    # We rely on the state from the previous test or just call it
    response = client.get("/realtime-compliance/project/API_TEST_1")
    assert response.status_code == 200
    assert response.json()["success"] is True

def test_get_risk_api():
    response = client.get("/realtime-compliance/risk/API_TEST_1")
    assert response.status_code == 200
    assert response.json()["risk_score"] > 0
