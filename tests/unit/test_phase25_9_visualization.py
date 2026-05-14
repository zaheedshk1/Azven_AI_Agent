import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.services.client_semantic_service import client_semantic_service

def test_lifestyle_visualization_data():
    """Verifies that the backend provides sufficient data for the LifestyleVisualizationPanel."""
    res = questionnaire_service.start_onboarding("viz_test")
    session_id = res["session_id"]
    
    # Simulate lifestyle-related answers
    questionnaire_service.submit_answer(session_id, Answer(question_id="LIFESTYLE_1", value="FREQUENTLY"))
    
    summary = questionnaire_service.get_summary(session_id)
    profile_data = client_semantic_service.analyze_client(summary["answers"])
    profile = profile_data["profile"]
    
    # Check for fields used in LifestyleVisualizationPanel.jsx
    assert "lifestyle" in profile
    # LIFESTYLE_1 = FREQUENTLY should map to SOCIAL lifestyle in the classifier
    assert "SOCIAL" in profile["lifestyle"]
    assert "activities" in profile_data
    assert len(profile_data["activities"]) > 0

from src.client_ai.models.questionnaire_models import Answer
