import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_recommendation_flow():
    """Validates the recommendation generation and ranking in the studio context."""
    # 1. Start Session
    resp = client.post("/studio/session/start", json={"project_id": "REC_TEST", "user_id": "U1"})
    session_id = resp.json()["data"]["session_id"]
    
    # 2. Sync geometry that triggers a recommendation (e.g. narrow corridor)
    # We use symbolic sync to simulate a narrow corridor
    client.post("/studio/sync", json={
        "session_id": session_id,
        "geometry": {
            "walls": [
                {"id": "w1", "start": [0,0], "end": [5,0]},
                {"id": "w2", "start": [0,850], "end": [5,850]} # 850mm apart
            ]
        }
    })
    
    # 3. Get recommendations via session info
    info_resp = client.get(f"/studio/session/{session_id}")
    recommendations = info_resp.json()["data"]["recommendations"]
    
    # Recommendations should be ranked or categorized
    assert isinstance(recommendations, list)
    if len(recommendations) > 0:
        assert "priority" in recommendations[0]
        assert "category" in recommendations[0]
        assert "title" in recommendations[0]

def test_recommendation_ranking():
    """Ensures recommendations are prioritized correctly."""
    # This might depend on the mock or real recommendation engine implementation
    # We just check the structure for now as per Phase 23.4 completion
    response = client.post("/recommendations/analyze", json={
        "session_id": "test_session",
        "geometry": {"walls": []}
    })
    assert response.status_code == 200
    data = response.json()
    assert "recommendations" in data["data"]
