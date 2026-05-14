import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.services.client_semantic_service import client_semantic_service
from src.client_ai.models.questionnaire_models import Answer

def test_family_requirement_data():
    """Verifies that the backend provides sufficient data for the FamilyRequirementPanel."""
    res = questionnaire_service.start_onboarding("family_test")
    session_id = res["session_id"]
    
    # Simulate family answers
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_1", value=5))
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_2", value=True)) # Elderly
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_3", value=True)) # Kids
    
    summary = questionnaire_service.get_summary(session_id)
    # Ensure answers are properly passed
    assert "BASIC_1" in summary["answers"]
    assert summary["answers"]["BASIC_1"] == 5

    profile_data = client_semantic_service.analyze_client(summary["answers"])
    family = profile_data["profile"]["family"]
    
    # Check for fields used in FamilyRequirementPanel.jsx
    assert family["total_count"] == 5
    assert family["has_elderly"] is True
    assert family["has_kids"] is True
