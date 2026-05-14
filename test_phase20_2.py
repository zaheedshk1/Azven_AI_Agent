import pytest
from src.agents.planning.engine.autonomous_planner import AutonomousPlanner
from src.agents.planning.models.planning_models import PlanningTask

@pytest.fixture
def planner():
    return AutonomousPlanner()

def test_dependency_resolution(planner):
    tasks = [
        PlanningTask(task_id="T1", agent_type="GEOMETRY", description="Parse IFC"),
        PlanningTask(task_id="T2", agent_type="SEMANTIC", description="Semantic Map"),
        PlanningTask(task_id="T3", agent_type="FIRE_SAFETY", description="Fire Check")
    ]
    dependencies = {
        "T2": ["T1"],
        "T3": ["T2"]
    }
    
    result = planner.generate_plan(tasks, dependencies)
    assert result["is_valid"] is True
    assert result["execution_order"] == ["T1", "T2", "T3"]

def test_parallel_execution_grouping(planner):
    tasks = [
        PlanningTask(task_id="T1", agent_type="GEOMETRY", description="Parse IFC"),
        PlanningTask(task_id="T2", agent_type="COST", description="Cost Analysis"),
        PlanningTask(task_id="T3", agent_type="LAYOUT", description="Layout Analysis")
    ]
    dependencies = {
        "T2": ["T1"],
        "T3": ["T1"]
    }
    
    result = planner.generate_plan(tasks, dependencies)
    assert result["is_valid"] is True
    plan = result["plan"]
    assert plan["total_steps"] == 2
    assert plan["steps"][0]["tasks"] == ["T1"]
    # T2 and T3 should be in step 2 (parallel)
    assert set(plan["steps"][1]["tasks"]) == {"T2", "T3"}

def test_circular_dependency_detection(planner):
    tasks = [
        PlanningTask(task_id="T1", agent_type="GEOMETRY", description="Task 1"),
        PlanningTask(task_id="T2", agent_type="SEMANTIC", description="Task 2")
    ]
    dependencies = {
        "T1": ["T2"],
        "T2": ["T1"]
    }
    
    result = planner.generate_plan(tasks, dependencies)
    assert result["is_valid"] is False
    assert "Circular dependency detected." in result["error"]

def test_priority_escalation(planner):
    # Within a parallel step, high priority agents should be listed first (determinism)
    tasks = [
        PlanningTask(task_id="T1", agent_type="GEOMETRY", description="Root"),
        PlanningTask(task_id="T2", agent_type="COST", description="Low Priority"),
        PlanningTask(task_id="T3", agent_type="FIRE_SAFETY", description="High Priority")
    ]
    dependencies = {
        "T2": ["T1"],
        "T3": ["T1"]
    }
    
    result = planner.generate_plan(tasks, dependencies)
    plan = result["plan"]
    # In step 2, T3 (FIRE_SAFETY, priority 1) should be before T2 (COST, priority 3)
    assert plan["steps"][1]["tasks"] == ["T3", "T2"]

def test_risk_detection(planner):
    # Deep dependency chain risk
    tasks = [PlanningTask(task_id=f"T{i}", agent_type="GEOMETRY", description=f"Task {i}") for i in range(12)]
    dependencies = {f"T{i+1}": [f"T{i}"] for i in range(11)}
    
    result = planner.generate_plan(tasks, dependencies)
    assert any(r["risk_id"] == "DEEP_DEPENDENCY_CHAIN" for r in result["risks"])

def test_trace_generation(planner):
    tasks = [PlanningTask(task_id="T1", agent_type="GEOMETRY", description="Task 1")]
    result = planner.generate_plan(tasks, {})
    assert "trace_id" in result
    trace = planner.trace_manager.get_trace(result["trace_id"])
    assert trace is not None
    assert trace.execution_order == ["T1"]

if __name__ == "__main__":
    # Manual check
    p = AutonomousPlanner()
    ts = [
        PlanningTask(task_id="P1", agent_type="GEOMETRY", description="Parsing"),
        PlanningTask(task_id="V1", agent_type="FIRE_SAFETY", description="Validation"),
        PlanningTask(task_id="C1", agent_type="COST", description="Estimation")
    ]
    deps = {"V1": ["P1"], "C1": ["P1"]}
    print(p.generate_plan(ts, deps))
