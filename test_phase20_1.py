import pytest
from src.agents.collaboration.engine.collaboration_orchestrator import CollaborationOrchestrator
from src.agents.registry import agent_registry as global_registry
from src.agents.base_agent import BaseAgent

# Mock Agent for testing
class MockAgent(BaseAgent):
    def __init__(self, name, return_data):
        self.name = name
        self.return_data = return_data

    def execute(self, payload):
        return self.return_data

@pytest.fixture
def orchestrator():
    orch = CollaborationOrchestrator()
    # Register mock agents in global registry
    global_registry.register("validation", MockAgent("validation", {"verdict": "FAIL", "reason": "Narrow corridor"}))
    global_registry.register("cost", MockAgent("cost", {"estimated_total": 15000, "currency": "USD"}))
    global_registry.register("spatial", MockAgent("spatial", {"efficiency_score": 0.6}))
    global_registry.register("bim_cognitive", MockAgent("bim_cognitive", {"occupancy": {"evacuation_adequacy": "INSUFFICIENT"}}))
    return orch

def test_agent_registration_and_metadata(orchestrator):
    meta = orchestrator.registry.get_metadata("validation")
    assert meta["domain"] == "COMPLIANCE"
    assert "CODE_VALIDATION" in meta["capabilities"]

def test_routing(orchestrator):
    # Intent: "Check cost and safety"
    agents = orchestrator.router.route_request("Check cost and safety")
    assert "cost" in agents
    assert "validation" in agents

def test_dependency_resolution(orchestrator):
    # Cost depends on validation
    ordered = orchestrator.dependency_engine.resolve_execution_order(["cost", "validation"])
    assert ordered == ["validation", "cost"]

def test_collaboration_workflow(orchestrator):
    payload = {"building_type": "OFFICE"}
    result = orchestrator.collaborate("Analyze cost, safety, spatial efficiency and BIM risks", payload)
    
    assert result["session_id"] is not None
    assert "validation" in result["agents_involved"]
    assert "cost" in result["agents_involved"]
    assert "spatial" in result["agents_involved"]
    assert "bim_cognitive" in result["agents_involved"]
    
    # Check Collaborative Insights
    insights = result["collaborative_insights"]
    assert len(insights) > 0
    assert any(i["insight_type"] == "COMPLIANCE_COST_CRITICAL" for i in insights)
    assert any(i["insight_type"] == "SPATIAL_SAFETY_RISK" for i in insights)

def test_conflict_resolution(orchestrator):
    # Mocking a conflict where two agents provide 'efficiency_score'
    global_registry.register("agent_a", MockAgent("agent_a", {"efficiency_score": 0.9}))
    global_registry.register("agent_b", MockAgent("agent_b", {"efficiency_score": 0.4}))
    
    orchestrator.registry.register_metadata("agent_a", "DOMAIN_A", ["CAP_A"], priority=10)
    orchestrator.registry.register_metadata("agent_b", "DOMAIN_B", ["CAP_B"], priority=5)
    
    outputs = {
        "agent_a": {"efficiency_score": 0.9},
        "agent_b": {"efficiency_score": 0.4}
    }
    
    resolution = orchestrator.conflict_resolver.resolve_conflicts(outputs)
    assert resolution["resolved_data"]["efficiency_score"] == 0.9
    assert len(resolution["conflicts"]) == 1

def test_memory_bus(orchestrator):
    orchestrator.memory_bus.push("test_key", "test_value", "test_agent")
    assert orchestrator.memory_bus.pull("test_key") == "test_value"

def test_trace_generation(orchestrator):
    payload = {"test": "data"}
    result = orchestrator.collaborate("Check cost", payload)
    trace = result["trace"]
    assert trace["trace_id"] == result["trace_id"]
    assert len(trace["steps"]) > 0

if __name__ == "__main__":
    # Manual check
    import json
    orch = CollaborationOrchestrator()
    global_registry.register("validation", MockAgent("validation", {"verdict": "FAIL"}))
    global_registry.register("cost", MockAgent("cost", {"estimated_total": 20000}))
    
    res = orch.collaborate("Check cost and safety", {})
    print(json.dumps(res, indent=2))
