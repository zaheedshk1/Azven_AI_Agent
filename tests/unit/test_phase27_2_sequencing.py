import pytest
from src.builder_ai.models.builder_models import (
    SiteActivity, TradeType, ExecutionPhase, MilestoneStatus, 
    Milestone, ExecutionDependency, LaborCategory, RiskLevel
)
from src.builder_ai.semantics.sequencing_engines import (
    ConstructionSequencingEngine, TradeDependencyEngine, 
    MilestoneTrackingEngine, ParallelWorkflowEngine,
    CriticalPathEngine, DelayPropagationEngine,
    TaskBlockingEngine, ExecutionRiskForecastEngine,
    SequenceOptimizationEngine
)
import uuid

@pytest.fixture
def sample_tasks():
    return [
        SiteActivity(
            id="T1", name="screeding", trade=TradeType.CIVIL, 
            phase=ExecutionPhase.SURFACE_FINISH, duration_days=3,
            labor_required={LaborCategory.HELPER: 2}
        ),
        SiteActivity(
            id="T2", name="waterproofing", trade=TradeType.CIVIL, 
            phase=ExecutionPhase.SURFACE_FINISH, duration_days=2,
            labor_required={LaborCategory.SKILLED: 1}
        ),
        SiteActivity(
            id="T3", name="tiling", trade=TradeType.FLOORING, 
            phase=ExecutionPhase.SURFACE_FINISH, duration_days=5,
            prerequisites=["T1", "T2"],
            labor_required={LaborCategory.SKILLED: 2}
        ),
        SiteActivity(
            id="T4", name="painting", trade=TradeType.PAINTING, 
            phase=ExecutionPhase.FINISHING_TOUCHES, duration_days=4,
            labor_required={LaborCategory.SKILLED: 1}
        )
    ]

def test_construction_sequencing(sample_tasks):
    engine = ConstructionSequencingEngine()
    sequenced = engine.analyze_sequence(sample_tasks)
    
    assert len(sequenced) == 4
    # SURFACE_FINISH should come before FINISHING_TOUCHES
    assert sequenced[0].phase == ExecutionPhase.SURFACE_FINISH
    assert sequenced[3].phase == ExecutionPhase.FINISHING_TOUCHES

def test_trade_dependency(sample_tasks):
    engine = TradeDependencyEngine()
    # Tiling depends on screeding and waterproofing in ontology
    deps = engine.resolve_dependencies(sample_tasks)
    
    tiling_deps = [d for d in deps if d.task_id == "T3"]
    assert len(tiling_deps) >= 2
    assert any(d.dependent_on_id == "T1" for d in tiling_deps)
    assert any(d.dependent_on_id == "T2" for d in tiling_deps)

def test_milestone_tracking():
    engine = MilestoneTrackingEngine()
    tasks = [
        SiteActivity(id="T1", name="A", trade=TradeType.CIVIL, phase=ExecutionPhase.SITE_PREP, duration_days=1, status=MilestoneStatus.COMPLETED, labor_required={}),
        SiteActivity(id="T2", name="B", trade=TradeType.CIVIL, phase=ExecutionPhase.SITE_PREP, duration_days=1, status=MilestoneStatus.IN_PROGRESS, labor_required={})
    ]
    milestone = Milestone(
        id="M1", name="Prep", description="D", target_date="2026-06-01",
        required_tasks=["T1", "T2"]
    )
    
    updated = engine.update_milestone_status(milestone, tasks)
    assert updated.status == MilestoneStatus.IN_PROGRESS
    
    tasks[1].status = MilestoneStatus.COMPLETED
    updated = engine.update_milestone_status(milestone, tasks)
    assert updated.status == MilestoneStatus.COMPLETED

def test_parallel_workflow(sample_tasks):
    engine = ParallelWorkflowEngine()
    opps = engine.identify_parallel_opportunities(sample_tasks)
    # T1 and T2 are same phase, same trade (CIVIL)
    assert len(opps) >= 1

def test_critical_path(sample_tasks):
    engine = CriticalPathEngine()
    cp = engine.calculate_critical_path(sample_tasks, [])
    assert len(cp) == 4
    # Longest task (T3 with 5 days) should be first in our simplified mock CP
    assert cp[0] == "T3"

def test_delay_propagation():
    engine = DelayPropagationEngine()
    deps = [ExecutionDependency(task_id="T2", dependent_on_id="T1", dependency_type="FS")]
    tasks = [
        SiteActivity(id="T1", name="A", trade=TradeType.CIVIL, phase=ExecutionPhase.SITE_PREP, duration_days=1, labor_required={}),
        SiteActivity(id="T2", name="B", trade=TradeType.CIVIL, phase=ExecutionPhase.SITE_PREP, duration_days=1, labor_required={})
    ]
    
    impact = engine.forecast_delay_impact("T1", 5, tasks, deps)
    assert "T2" in impact.impacted_tasks
    assert impact.source_delay_days == 5

def test_task_blocking(sample_tasks):
    engine = TaskBlockingEngine()
    # T1 and T2 block T3
    sample_tasks[0].status = MilestoneStatus.PENDING
    sample_tasks[1].status = MilestoneStatus.PENDING
    blockers = engine.detect_blockers(sample_tasks)
    
    assert "screeding" in blockers
    assert "tiling" in blockers["screeding"]

def test_risk_forecasting(sample_tasks):
    engine = ExecutionRiskForecastEngine()
    # Add a high duration task in critical phase
    sample_tasks.append(SiteActivity(
        id="T5", name="huge_tiling", trade=TradeType.FLOORING,
        phase=ExecutionPhase.SURFACE_FINISH, duration_days=15,
        labor_required={}
    ))
    risks = engine.forecast_risks(sample_tasks, [])
    assert len(risks) > 0
    assert any(r.level == RiskLevel.HIGH for r in risks)

def test_sequence_optimization(sample_tasks):
    engine = SequenceOptimizationEngine()
    optimized = engine.optimize_sequence(sample_tasks)
    assert len(optimized) == 4
    # Simple sort by phase and duration
    assert optimized[0].phase == ExecutionPhase.SURFACE_FINISH
