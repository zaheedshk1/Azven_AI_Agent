import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.models.questionnaire_models import Answer

def test_onboarding_lifecycle():
    # 1. Start Onboarding
    start_result = questionnaire_service.start_onboarding("client_123")
    session_id = start_result["session_id"]
    assert session_id is not None
    assert start_result["next_question"]["id"] == "BASIC_1"

    # 2. Submit Answer (BASIC_1)
    ans1 = Answer(question_id="BASIC_1", value=4)
    res1 = questionnaire_service.submit_answer(session_id, ans1)
    assert res1["next_question"]["id"] == "BASIC_2"
    
    # 3. Submit Answer (BASIC_2 - Elderly)
    ans2 = Answer(question_id="BASIC_2", value=True)
    res2 = questionnaire_service.submit_answer(session_id, ans2)
    assert res2["next_question"]["id"] == "BASIC_3"
    assert res2["scores"]["accessibility_need"] > 0

    # 4. Submit Answer (BASIC_3 - Kids) -> Triggers follow-up
    ans3 = Answer(question_id="BASIC_3", value=True)
    res3 = questionnaire_service.submit_answer(session_id, ans3)
    assert res3["next_question"]["id"] == "KIDS_1"
    
    # 5. Submit Answer (KIDS_1)
    ans4 = Answer(question_id="KIDS_1", value=["KID", "TEENAGER"])
    res4 = questionnaire_service.submit_answer(session_id, ans4)
    assert res4["next_question"]["category"] == "LIFESTYLE"

def test_conditional_logic_skipping():
    result = questionnaire_service.start_onboarding("client_skip")
    session_id = result["session_id"]
    
    # Answer NO to KIDS (BASIC_3)
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_1", value=2))
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_2", value=False))
    
    res = questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_3", value=False))
    
    # KIDS_1 should be skipped, should move to LIFESTYLE
    assert res["next_question"]["id"] != "KIDS_1"
    assert res["next_question"]["category"] == "LIFESTYLE"

def test_summary_and_priorities():
    result = questionnaire_service.start_onboarding("client_summary")
    session_id = result["session_id"]
    
    # Set high scores and specific answers
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_1", value=5))
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_2", value=True)) # Elderly
    questionnaire_service.submit_answer(session_id, Answer(question_id="WORK_1", value=True)) # WFH
    questionnaire_service.submit_answer(session_id, Answer(question_id="WORK_2", value=True)) # Private Office
    
    summary = questionnaire_service.get_summary(session_id)
    
    assert "ELDERLY_ACCESSIBILITY" in summary["priorities"]["HIGH"]
    assert "REMOTE_WORKSPACE" in summary["priorities"]["HIGH"]
    assert summary["scores"]["workspace_intensity"] > 0
