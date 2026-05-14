import pytest
from src.domains.legal.agent import LegalDomainAgent
from src.core.contracts.types import FinalResponse

def test_legal_agent_validation():
    agent = LegalDomainAgent()
    
    # Valid input (Pass)
    params = {
        "contract_type": "employment",
        "notice_period_days": 45,
        "termination_clause_present": True
    }
    
    response = agent.validate(params)
    assert response.verdict.is_allowed is True
    assert "All legal requirements met" in response.content

    # Invalid input (Fail: 15 days < 30 days)
    params["notice_period_days"] = 15
    response = agent.validate(params)
    assert response.verdict.is_allowed is False
    assert "FAIL: notice_period_days (15) is less than minimum 30" in response.content
    assert any("Indian Contract Act 2023" in s for s in response.sources)

def test_legal_agent_metadata():
    agent = LegalDomainAgent()
    assert agent.can_handle("legal")
    assert "notice_period_days" in agent.get_required_fields()
