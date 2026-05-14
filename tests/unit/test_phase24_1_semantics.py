import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_full_semantic_analysis_api():
    """Validates the full semantic analysis endpoint."""
    response = client.post("/interior/semantic/analyze", json={
        "session_id": "TEST_SESSION",
        "geometry": {
            "rooms": [
                {"id": "R1", "area": 12.0, "bounds": [0, 0, 4000, 3000]},
                {"id": "R2", "area": 4.0, "bounds": [4000, 0, 6000, 2000]}
            ]
        },
        "topology": [
            {"room_a": "R1", "room_b": "R2", "type": "DOOR"}
        ]
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "classifications" in data["data"]
    
    # Check for trace presence
    classifications = data["data"]["classifications"]
    assert len(classifications) == 2
    assert "trace" in classifications[0]
    assert "reasoning_steps" in classifications[0]["trace"]

def test_room_functional_inference_api():
    """Validates functional inference via API."""
    response = client.get("/interior/semantic/function/BEDROOM")
    assert response.status_code == 200
    assert "SLEEPING" in response.json()["functions"]

def test_furniture_mapping_api():
    """Validates furniture mapping via API."""
    response = client.get("/interior/semantic/furniture/LIVING_ROOM")
    assert response.status_code == 200
    assert any("SOFA" in f for f in response.json()["furniture"])
