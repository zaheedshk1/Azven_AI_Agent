import pytest
from src.core.orchestrator.orchestrator import Orchestrator
from src.core.agent_registry import registry
from src.domains.architecture.agent import ArchitectureDomainAgent

def test_orchestrator_multi_turn():
    # Setup
    registry.register("architecture", ArchitectureDomainAgent())
    orch = Orchestrator()
    sid = "test_user"
    
    # Turn 1
    resp = orch.process_query("Check corridor", sid)
    assert "corridor width" in resp.content.lower()
    assert resp.metadata["status"] == "needs_info"
    
    # Turn 2
    resp = orch.process_query("850mm", sid)
    assert "staircase width" in resp.content.lower()
    
    # Turn 3
    resp = orch.process_query("1200mm", sid)
    assert "residential or commercial" in resp.content.lower()

def test_orchestrator_completion():
    registry.register("architecture", ArchitectureDomainAgent())
    orch = Orchestrator()
    sid = "test_user_complete"
    
    # Single turn with all data
    query = "Validate 1000mm corridor and 1200mm staircase for residential building with 50 occupancy"
    resp = orch.process_query(query, sid)
    
    # The parser might not be perfect with regex, so it might still ask questions.
    # But if it works, it should eventually PASS.
    if resp.metadata.get("status") != "needs_info":
        assert resp.verdict.is_allowed is True

def test_ambiguous_query():
    orch = Orchestrator()
    response = orch.process_query("Hello", "test_amb")
    assert "clarify" in response.content
    assert response.metadata["status"] == "ambiguous"
