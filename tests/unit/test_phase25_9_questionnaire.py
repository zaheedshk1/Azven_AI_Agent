import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.models.questionnaire_models import Answer

def test_adaptive_questionnaire_depth():
    """Verifies the adaptive nature of the questionnaire engine."""
    res = questionnaire_service.start_onboarding("adaptive_test")
    session_id = res["session_id"]
    
    # Q1: BASIC_1 (Members) -> 4
    res = questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_1", value=4))
    assert res["next_question"]["id"] == "BASIC_2"
    
    # Q2: BASIC_2 (Elderly) -> True
    res = questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_2", value=True))
    assert res["next_question"]["id"] == "BASIC_3"
    
    # Q3: BASIC_3 (Kids) -> True -> Should trigger KIDS_1
    res = questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_3", value=True))
    assert res["next_question"]["id"] == "KIDS_1"
    
    # Q4: KIDS_1 -> ["KID"] -> Should go to LIFESTYLE
    res = questionnaire_service.submit_answer(session_id, Answer(question_id="KIDS_1", value=["KID"]))
    assert res["next_question"]["category"] == "LIFESTYLE"
