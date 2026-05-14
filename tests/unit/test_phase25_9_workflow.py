import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.services.client_semantic_service import client_semantic_service
from src.client_ai.financial.services.financial_service import FinancialService
from src.client_ai.emotional.services.emotional_service import EmotionalService
from src.client_ai.recommendation.services.recommendation_service import ClientRecommendationOrchestrator
from src.client_ai.models.questionnaire_models import Answer

def test_full_onboarding_workflow_logic():
    """Tests the full logic transition from questionnaire to downstream analysis."""
    # 1. Start session
    start_res = questionnaire_service.start_onboarding("workflow_test_client")
    session_id = start_res["session_id"]
    
    # 2. Complete a minimal set of questions
    # Note: In a real scenario, we'd loop until is_complete
    # For this test, we simulate the results that would be used by WorkflowManager.js
    
    # Answer some basics
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_1", value=4))
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_2", value=True)) # Elderly
    questionnaire_service.submit_answer(session_id, Answer(question_id="BASIC_3", value=True)) # Kids
    
    # Get summary (this would happen after is_complete is true in the real flow)
    summary = questionnaire_service.get_summary(session_id)
    profile_data = client_semantic_service.analyze_client(summary["answers"])
    profile = profile_data["profile"]
    
    # 3. Verify Downstream Analysis (parallel calls in JS)
    fin_service = FinancialService()
    emotional_service = EmotionalService()
    rec_orchestrator = ClientRecommendationOrchestrator()
    
    # Pre-process profile for downstream services (some expect dict, some expect model)
    # The routes usually handle this, but here we call services directly
    
    fin_analysis = fin_service.analyze_client_finances(profile)
    emotional_analysis = emotional_service.analyze_emotional_intent(profile, {"rooms": []})
    
    # Recommendation bundle needs budget tier etc.
    profile_with_fin = {**profile, "budget_tier": fin_analysis.profile.tier}
    rec_bundle = rec_orchestrator.generate_bundle(profile_with_fin, {"rooms": []})
    
    # Assertions for Workflow Completeness
    assert profile["category"] == "JOINT_FAMILY"
    assert fin_analysis.profile.tier is not None
    assert emotional_analysis.profile.primary_intent.dominant_mood is not None
    assert len(rec_bundle.recommendations) > 0
