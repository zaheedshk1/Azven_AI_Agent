import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.models.questionnaire_models import Answer

def test_session_state_persistence():
    """Verifies that onboarding session state is persisted correctly."""
    res = questionnaire_service.start_onboarding("state_test")
    session_id = res["session_id"]
    
    # Submit some answers
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_1", value=3))
    
    # Retrieve state
    state = questionnaire_service.session_manager.get_state(session_id)
    assert state is not None
    assert state.answers["BASIC_1"] == 3
    assert "BASIC_1" in state.completed_questions
    
    # Ensure a second session is independent
    res2 = questionnaire_service.start_onboarding("state_test_2")
    session_id2 = res2["session_id"]
    state2 = questionnaire_service.session_manager.get_state(session_id2)
    assert "BASIC_1" not in state2.answers
