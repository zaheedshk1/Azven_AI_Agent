import json
import pytest
from src.bim.cognitive.engine.bim_cognitive_orchestrator import BIMCognitiveOrchestrator
from src.bim.cognitive.models.cognitive_models import BIMCognitiveRequest

@pytest.fixture
def orchestrator():
    return BIMCognitiveOrchestrator()

def test_full_cognitive_analysis(orchestrator):
    request = BIMCognitiveRequest(
        ifc_data={
            "systems": ["ARCHITECTURE", "STRUCTURE", "MEP", "OCCUPANCY", "EGRESS"]
        },
        project_context={
            "project_name": "Cognitive Tower",
            "occupancy": "PUBLIC_ASSEMBLY",
            "floors": 25,
            "violations": ["NARROW_CORRIDOR", "PLUMBING_STACK_ALIGNMENT_FAILURE", "MEP_CLASH"],
            "corridor_width": 1100,
            "exit_count": 1,
            "fire_rating": 60
        }
    )
    
    result = orchestrator.analyze_cognitive(request)
    
    # 1. Dependency Reasoning
    assert len(result.dependencies) > 0
    assert any(d.source_system == "OCCUPANCY" for d in result.dependencies)
    
    # 2. Failure Propagation
    assert len(result.failures) > 0
    assert any("EGRESS_FAILURE" in f.propagation_chain for f in result.failures)
    
    # 3. Building-Wide Risk Analysis
    assert len(result.risks) > 0
    assert any(r.risk_category == "FIRE" for r in result.risks)
    
    # 4. Occupancy Intelligence
    assert result.occupancy is not None
    assert result.occupancy.evacuation_adequacy == "INSUFFICIENT"
    
    # 5. Operational Intelligence
    assert len(result.operations) > 0
    assert any(o.conflict_type == "PLUMBING_STACK_DISCONTINUITY" for o in result.operations)
    
    # 6. Semantic Reasoning
    assert len(result.semantic_conclusions) > 0
    assert any("High-density gathering facility" in c.conclusion for c in result.semantic_conclusions)
    
    # 7. Cognitive Trace
    assert len(result.trace.reasoning_steps) >= 4
    assert result.trace.final_recommendation != ""

def test_dependency_reasoning(orchestrator):
    request = BIMCognitiveRequest(
        ifc_data={"systems": ["STAIRCASE"]},
        project_context={"project_name": "Test Dependencies"}
    )
    result = orchestrator.analyze_cognitive(request)
    
    stair_deps = [d for d in result.dependencies if d.source_system == "STAIRCASE"]
    assert len(stair_deps) > 0
    assert "STRUCTURE" in stair_deps[0].dependency_chain

def test_failure_propagation(orchestrator):
    request = BIMCognitiveRequest(
        ifc_data={"systems": []},
        project_context={
            "violations": ["MEP_CLASH"]
        }
    )
    result = orchestrator.analyze_cognitive(request)
    assert any("ACCESSIBILITY_CONFLICT" in f.propagation_chain for f in result.failures)

def test_status_endpoint(orchestrator):
    status = orchestrator.get_status()
    assert "status" in status
    assert len(status["capabilities"]) == 6

if __name__ == "__main__":
    # Manual execution check
    orch = BIMCognitiveOrchestrator()
    req = BIMCognitiveRequest(
        ifc_data={"systems": ["ARCHITECTURE", "OCCUPANCY"]},
        project_context={
            "project_name": "Demo Building",
            "occupancy": "COMMERCIAL",
            "violations": ["NARROW_CORRIDOR"],
            "corridor_width": 1200
        }
    )
    res = orch.analyze_cognitive(req)
    print(json.dumps(res.model_dump(), indent=2))
