import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_client_studio_status():
    """Test the status endpoint of the Client AI Studio."""
    response = client.get("/client/studio/status")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "Client AI Studio Active"
    assert "active_sessions" in data
    assert data["version"] == "1.0.0"

def test_client_studio_websocket_connection():
    """Test that we can connect to the Client AI Studio WebSocket."""
    with client.websocket_connect("/client/studio/ws/test_session_25_9") as websocket:
        # Just connecting and disconnecting is a basic test
        pass

def test_client_onboarding_integration():
    """Test starting onboarding through the API."""
    # This calls questionnaire_routes but is relevant for the studio dashboard
    response = client.post("/client/questionnaire/start", json={"client_id": "test_client_25_9"})
    assert response.status_code == 200
    data = response.json()
    assert "session_id" in data
    assert "next_question" in data

def test_client_questionnaire_answer():
    """Test submitting an answer through the API."""
    # Start session
    start_res = client.post("/client/questionnaire/start", json={"client_id": "test_answer_25_9"})
    session_id = start_res.json()["session_id"]
    
    # Submit answer
    response = client.post("/client/questionnaire/answer", json={
        "session_id": session_id,
        "question_id": "BASIC_1",
        "answer": 4
    })
    assert response.status_code == 200
    data = response.json()
    assert "next_question" in data
    assert "current_profile" in data
    assert "progress" in data
