import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.financial.services.financial_service import FinancialService
from src.client_ai.models.questionnaire_models import Answer

def test_budget_visualization_data():
    """Verifies that the backend provides sufficient data for the BudgetVisualizationPanel."""
    res = questionnaire_service.start_onboarding("budget_test")
    session_id = res["session_id"]
    
    # Simulate financial answers
    questionnaire_service.submit_answer(session_id, Answer(question_id="BUDGET_1", value=["Italian Marble"]))
    
    summary = questionnaire_service.get_summary(session_id)
    fin_service = FinancialService()
    fin_analysis = fin_service.analyze_client_finances(summary["answers"])
    
    # Check for fields used in BudgetVisualizationPanel.jsx
    assert fin_analysis.profile.tier is not None
    assert fin_analysis.expectations.realism_score >= 0
    assert fin_analysis.phasing.phases is not None
    assert len(fin_analysis.phasing.phases) > 0
    assert fin_analysis.roi_analysis is not None
