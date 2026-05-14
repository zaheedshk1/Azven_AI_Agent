import pytest
from src.domains.architecture.agent import ArchitectureDomainAgent
from src.core.contracts.types import FinalResponse

def test_architecture_agent_validation():
    agent = ArchitectureDomainAgent()
    
    # Valid input
    params = {
        "corridor_width": 1000,
        "staircase_width": 1200,
        "building_type": "residential",
        "occupancy": 50
    }
    
    response = agent.validate(params)
    assert response.verdict.is_allowed is True
    assert "All architectural requirements met" in response.content
    assert any("NBC 2016" in s for s in response.sources)

    # Invalid input (narrow corridor)
    params["corridor_width"] = 800
    response = agent.validate(params)
    assert response.verdict.is_allowed is False
    assert "FAIL: corridor_width (800) is less than minimum 900" in response.content

def test_architecture_agent_metadata():
    agent = ArchitectureDomainAgent()
    assert agent.can_handle("architecture")
    assert "corridor_width" in agent.get_required_fields()
