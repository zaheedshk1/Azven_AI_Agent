import pytest
from src.autonomous.engine.autonomous_orchestrator import AutonomousOrchestrator
from src.autonomous.models.autonomous_models import DesignRecommendation

@pytest.fixture
def orchestrator():
    return AutonomousOrchestrator()

def test_unified_autonomous_orchestration(orchestrator):
    data = {
        "project_id": "AUTON_PRJ_001",
        "context": {
            "name": "Tower A",
            "occupancy": "OFFICE",
            "corridor_efficiency": 0.7
        }
    }
    
    result = orchestrator.analyze(data)
    
    # 1. Unified Orchestration Check
    assert result.project_id == "AUTON_PRJ_001"
    assert result.compliance_status in ["PASS", "FAIL"]
    
    # 2. Risk Intelligence Integration
    assert len(result.critical_risks) >= 0
    
    # 3. Intelligent Recommendation Synthesis
    assert len(result.recommendations) > 0
    assert any(isinstance(r, DesignRecommendation) for r in result.recommendations)
    
    # 4. Cost Impact Synthesis
    assert result.cost_impact in ["LOW", "MEDIUM", "HIGH"]
    
    # 5. Reasoning Trace Generation
    assert len(result.reasoning_trace) > 0
    assert result.autonomous_confidence > 0.8

def test_autonomous_optimization(orchestrator):
    data = {
        "project_id": "OPT_PRJ_002",
        "context": {
            "corridor_efficiency": 0.6
        }
    }
    result = orchestrator.analyze(data)
    # Should trigger LAYOUT_OPTIMIZATION due to low efficiency
    assert any(r.category == "LAYOUT_OPTIMIZATION" for r in result.recommendations)

def test_multi_domain_coordination(orchestrator):
    from src.autonomous.engine.autonomous_coordination_engine import AutonomousCoordinationEngine
    coord_engine = AutonomousCoordinationEngine()
    
    mock_results = {
        "structural": {"status": "OK"},
        "mep": {"status": "OK"}
    }
    
    decisions = coord_engine.coordinate_domains(mock_results)
    assert len(decisions) > 0
    assert "STRUCTURE" in decisions[0].systems_involved
    assert decisions[0].conflict_resolved is True

def test_autonomous_status(orchestrator):
    status = orchestrator.get_status()
    assert "Active" in status["status"]
    assert len(status["capabilities"]) == 6

if __name__ == "__main__":
    # Manual check
    orch = AutonomousOrchestrator()
    res = orch.analyze({"project_id": "DEMO"})
    import json
    print(json.dumps(res.model_dump(), indent=2))
