import pytest
from src.core.orchestrator.orchestrator import Orchestrator
from src.core.agent_registry import registry
from src.domains.architecture.agent import ArchitectureDomainAgent
from src.core.contracts.types import StructuredResponse

@pytest.fixture(autouse=True)
def setup_agents():
    registry.register("architecture", ArchitectureDomainAgent())

def test_phase8_full_flow():
    orchestrator = Orchestrator()
    
    # Query that should pass
    query = "Validate 1000mm corridor, 1200mm staircase, 50 occupancy for residential as per NBC"
    response = orchestrator.process_query(query)
    
    assert isinstance(response, StructuredResponse)
    assert response.verdict == "PASS"
    assert response.version == "NBC"
    assert len(response.citations) > 0
    assert response.explanation is not None
    assert response.recommendation is not None
    assert response.confidence == "High"

def test_phase8_insufficient_data():
    orchestrator = Orchestrator()
    
    # Query that is missing fields
    query = "Validate corridor for residential"
    response = orchestrator.process_query(query)
    
    assert isinstance(response, StructuredResponse)
    assert response.verdict == "INSUFFICIENT_DATA"
    assert response.confidence == "Medium"
    assert "architecture" in response.metadata.get("domain", "")

def test_phase8_fail_flow():
    orchestrator = Orchestrator()
    
    # Query that should fail (NBC: 900mm, we give 800mm)
    query = "Validate 800mm corridor, 1200mm staircase, 50 occupancy for residential as per NBC"
    response = orchestrator.process_query(query)
    
    assert isinstance(response, StructuredResponse)
    assert response.verdict == "FAIL"
    assert response.version == "NBC"
    # The mock LLM explanation might not use the word "fail" but should describe the failure.
    explanation_lower = response.explanation.lower()
    assert any(kw in explanation_lower for kw in ["below", "requirement", "insufficient", "fail"])
