import pytest
from src.interior_ai.coordination.coordination_engine import CoordinationEngine
from src.interior_ai.coordination.interior_multi_agent_orchestrator import InteriorMultiAgentOrchestrator
from src.interior_ai.coordination.agent_registry import interior_agent_registry
from src.interior_ai.coordination.coordination_models import AgentMetadata, AgentCapability, AgentPriority

@pytest.fixture
def coordination_engine():
    return CoordinationEngine()

@pytest.fixture
def orchestrator():
    return InteriorMultiAgentOrchestrator()

def test_coordination_engine_initialization(coordination_engine):
    assert coordination_engine.session_manager is not None
    assert coordination_engine.priority_engine is not None
    assert coordination_engine.reasoning_engine is not None

def test_agent_registry_priority_order():
    # Registry is already populated in __init__.py
    agents = interior_agent_registry.list_agents()
    assert len(agents) > 0
    
    priority_order = interior_agent_registry.get_priority_order()
    assert "ComplianceAI" in priority_order
    # ComplianceAI should be first because it's CRITICAL
    assert priority_order[0] == "ComplianceAI"

def test_coordination_cycle_execution(coordination_engine):
    session_id = "test_session_123"
    design_data = {"room_id": "living_room", "furniture": []}
    
    result = coordination_engine.coordinate(session_id, design_data)
    
    assert result["session_id"] == session_id
    assert "conflicts" in result
    assert "consensus" in result
    assert "recommendations" in result
    assert "reasoning" in result
    assert "timeline" in result
    
    # Verify timeline has events
    assert len(result["timeline"]) > 0
    assert result["timeline"][0]["type"] == "COORDINATION_START"
    assert result["timeline"][-1]["type"] == "COORDINATION_COMPLETE"

def test_orchestrator_delegation(orchestrator):
    session_id = "orch_session_456"
    design_data = {"test": "data"}
    
    result = orchestrator.analyze_design(session_id, design_data)
    assert result["session_id"] == session_id
    assert "timeline" in result

def test_conflict_detection_simulation(coordination_engine):
    # This test assumes the conflict engine has some default logic
    session_id = "conflict_session"
    design_data = {"elements": [{"id": 1}, {"id": 2}]}
    
    result = coordination_engine.coordinate(session_id, design_data)
    # Even if mock agents don't return conflicts, the structure should be correct
    assert isinstance(result["conflicts"], list)

def test_consensus_calculation(coordination_engine):
    session_id = "consensus_session"
    design_data = {"room": "kitchen"}
    
    result = coordination_engine.coordinate(session_id, design_data)
    assert "overall_score" in result["consensus"]
    assert result["consensus"]["overall_score"] >= 0.0

def test_session_persistence(coordination_engine):
    session_id = "persistent_session"
    coordination_engine.coordinate(session_id, {})
    
    session = coordination_engine.session_manager.get_session(session_id)
    assert session is not None
    assert len(session.event_timeline) > 0
