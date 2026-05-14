import pytest
from src.domains.finance.agent import FinanceDomainAgent
from src.core.contracts.types import FinalResponse

def test_finance_agent_validation():
    agent = FinanceDomainAgent()
    
    # Valid input
    params = {
        "project_budget_lakhs": 100,
        "estimated_cost_lakhs": 90,
        "contingency_percent": 10
    }
    response = agent.validate(params)
    assert response.verdict.is_allowed is True

    # Budget fail
    params["estimated_cost_lakhs"] = 120
    response = agent.validate(params)
    assert response.verdict.is_allowed is False
    assert "exceeds" in response.content

    # Contingency fail (too low)
    params["estimated_cost_lakhs"] = 90
    params["contingency_percent"] = 3
    response = agent.validate(params)
    assert response.verdict.is_allowed is False
    assert "less than minimum 5" in response.content

    # Contingency fail (too high)
    params["contingency_percent"] = 20
    response = agent.validate(params)
    assert response.verdict.is_allowed is False
    assert "exceeds maximum 15" in response.content

def test_finance_agent_metadata():
    agent = FinanceDomainAgent()
    assert agent.can_handle("finance")
    assert "project_budget_lakhs" in agent.get_required_fields()
