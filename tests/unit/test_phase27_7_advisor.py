import pytest
from src.builder_ai.models.builder_models import (
    SiteActivity, TradeType, ExecutionPhase, MilestoneStatus,
    OptimizationTarget, ExecutionConflict, ExecutionConflictType,
    RiskLevel, ExecutionBottleneck, LaborCrew, LaborCategory,
    RecoveryPlan, RecoveryAction
)
from src.builder_ai.semantics.advisor_engines import (
    ConstructionOptimizationEngine, ExecutionConflictResolutionEngine,
    LaborRecommendationEngine, SequencingOptimizationEngine,
    DelayRecoveryRecommendationEngine, ResourceBalancingEngine,
    DynamicRecoveryOptimizationEngine
)

@pytest.fixture
def sample_activities():
    return [
        SiteActivity(id="T1", name="A", trade=TradeType.CIVIL, phase=ExecutionPhase.STRUCTURAL, duration_days=10, labor_required={}),
        SiteActivity(id="T2", name="B", trade=TradeType.CIVIL, phase=ExecutionPhase.STRUCTURAL, duration_days=5, labor_required={})
    ]

def test_construction_optimization(sample_activities):
    engine = ConstructionOptimizationEngine()
    plan = engine.optimize_execution(sample_activities, OptimizationTarget.DURATION)
    assert plan.optimized_estimated_days < plan.original_estimated_days
    assert len(plan.actions) > 0

def test_conflict_resolution():
    engine = ExecutionConflictResolutionEngine()
    conflicts = [
        ExecutionConflict(
            id="C1", type=ExecutionConflictType.TRADE_OVERLAP,
            description="D", involved_task_ids=["T1", "T2"],
            severity=RiskLevel.HIGH, resolution_strategy="S"
        )
    ]
    resolutions = engine.resolve_conflicts(conflicts)
    assert len(resolutions) == 1
    assert "Stagger shifts" in resolutions[0]

def test_labor_recommendation():
    engine = LaborRecommendationEngine()
    bottlenecks = [ExecutionBottleneck(id="B1", description="D", impacted_tasks=["T1"], severity=RiskLevel.HIGH, root_cause="R")]
    recs = engine.recommend_labor_changes(bottlenecks, [])
    assert len(recs) == 1
    assert recs[0].recommended_action == "ADD_SKILLED_LABOR"

def test_sequencing_optimization(sample_activities):
    engine = SequencingOptimizationEngine()
    # T1=10 days, T2=5 days. Descending sort by duration within phase
    optimized = engine.optimize_sequencing(sample_activities)
    assert optimized[0].id == "T1"

def test_delay_recovery():
    engine = DelayRecoveryRecommendationEngine()
    strategies = engine.suggest_recovery(["MOCK_DELAY"])
    assert len(strategies) > 0
    assert "Accelerate" in strategies[0]

def test_resource_balancing():
    engine = ResourceBalancingEngine()
    req = {"SKILLED": 10.0}
    avail = {"SKILLED": 8.0}
    balances = engine.balance_resources(req, avail)
    assert balances[0].is_balanced is False
    assert balances[0].surplus_deficit == -2.0

def test_dynamic_recovery():
    engine = DynamicRecoveryOptimizationEngine()
    plan = RecoveryPlan(
        id="R1", target_milestone_id="M1", 
        actions=[RecoveryAction(action_type="A", description="D", estimated_days_saved=1)],
        confidence_level=0.9
    )
    adapted = engine.adapt_recovery(plan, 5.0)
    assert adapted.confidence_level < 0.9
