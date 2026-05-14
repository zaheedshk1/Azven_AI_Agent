import os
import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.reasoning.feedback.engine.feedback_engine import FeedbackEngine
from src.reasoning.feedback.storage.feedback_store import FeedbackStore
from src.reasoning.feedback.engine.recommendation_scorer import RecommendationScorer

client = TestClient(app)

@pytest.fixture
def feedback_engine():
    # Use temporary storage for testing
    test_path = "src/knowledge/data/reasoning/test_feedback_store.json"
    if os.path.exists(test_path):
        os.remove(test_path)
    
    store = FeedbackStore(storage_path=test_path)
    engine = FeedbackEngine(store=store)
    yield engine
    
    # Cleanup
    if os.path.exists(test_path):
        os.remove(test_path)

def test_feedback_storage(feedback_engine):
    """Verify that outcomes can be recorded and retrieved."""
    entry = feedback_engine.record_outcome(
        project_id="P1",
        issue_type="CORRIDOR_WIDTH",
        action="ACCEPTED",
        outcome="SUCCESS",
        recommendation_id="REC_001"
    )
    
    assert entry.project_id == "P1"
    assert entry.outcome == "SUCCESS"
    
    history = feedback_engine.store.get_by_project("P1")
    assert len(history) == 1
    assert history[0].feedback_id == entry.feedback_id

def test_recommendation_scoring(feedback_engine):
    """Verify that recommendation scores are calculated correctly."""
    # Add multiple outcomes for one recommendation
    feedback_engine.record_outcome("P1", "ISSUE", "ACCEPTED", "SUCCESS", "REC_1")
    feedback_engine.record_outcome("P2", "ISSUE", "ACCEPTED", "SUCCESS", "REC_1")
    feedback_engine.record_outcome("P3", "ISSUE", "MODIFIED", "SUCCESS", "REC_1", human_override=True)
    
    stats = feedback_engine.scorer.get_effectiveness_score("REC_1")
    assert stats["historical_success_rate"] == 1.0
    assert stats["future_risk_probability"] > 0.0 # because of override

def test_correction_tracking(feedback_engine):
    """Verify that human overrides are tracked."""
    feedback_engine.record_outcome(
        "P1", "STAIRCASE", "MODIFIED", "SUCCESS", 
        human_override=True, 
        alternative_action="Added secondary staircase"
    )
    
    overrides = feedback_engine.correction_engine.analyze_overrides()
    assert len(overrides) == 1
    assert overrides[0]["issue_type"] == "STAIRCASE"
    assert "Added secondary staircase" in overrides[0]["alternative_strategies"]

def test_confidence_refinement(feedback_engine):
    """Verify that confidence refined based on history."""
    # Build high success history for REC_1
    for _ in range(5):
        feedback_engine.record_outcome("PX", "T", "A", "SUCCESS", "REC_1")
        
    refined = feedback_engine.confidence_refiner.refine_confidence(0.7, "REC_1")
    assert refined > 0.7 # Success boost

def test_feedback_api_store():
    """Verify the /feedback/store endpoint."""
    payload = {
        "project_id": "API_P1",
        "issue_type": "FIRE_SAFETY",
        "action": "ACCEPTED",
        "outcome": "SUCCESS",
        "recommendation_id": "API_REC_1"
    }
    response = client.post("/feedback/store", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "success"

def test_feedback_api_stats():
    """Verify the statistics endpoints."""
    # Store some data first
    client.post("/feedback/store", json={
        "project_id": "P1", "issue_type": "T", "action": "A", "outcome": "SUCCESS", "recommendation_id": "R1"
    })
    
    response = client.get("/feedback/recommendations/stats")
    assert response.status_code == 200
    assert "R1" in response.json()["stats"]

def test_system_stability():
    """Confirm existing systems remain stable."""
    assert client.get("/knowledge/rules").status_code == 200
    assert client.get("/conflicts/status").status_code == 200
