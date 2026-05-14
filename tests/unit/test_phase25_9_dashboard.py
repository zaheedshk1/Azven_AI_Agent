import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_onboarding_dashboard_integration():
    """Test the API endpoints that power the ClientOnboardingDashboard."""
    # 1. Start Onboarding
    response = client.post("/client/questionnaire/start", json={"client_id": "dash_test"})
    assert response.status_code == 200
    data = response.json()
    session_id = data["session_id"]
    
    # 2. Submit Answer and check dashboard requirements (progress, profile, next_q)
    response = client.post("/client/questionnaire/answer", json={
        "session_id": session_id,
        "question_id": "BASIC_1",
        "answer": 4
    })
    assert response.status_code == 200
    data = response.json()
    
    assert "progress" in data
    assert "current_profile" in data
    assert "next_question" in data
    
    # 3. Check status endpoint
    status_res = client.get("/client/studio/status")
    assert status_res.status_code == 200
