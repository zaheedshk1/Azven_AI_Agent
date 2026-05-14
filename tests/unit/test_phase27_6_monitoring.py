import pytest
from src.builder_ai.models.builder_models import (
    SiteActivity, TradeType, ExecutionPhase, MilestoneStatus,
    Milestone, RiskLevel, DelayEvent, ExecutionBottleneck,
    ExecutionHealthScore, HealthCategory
)
from src.builder_ai.semantics.monitoring_engines import (
    ProgressTrackingEngine, MilestoneCompletionEngine, DelayDetectionEngine,
    SiteStatusEngine, ProgressForecastEngine, BottleneckIdentificationEngine,
    CompletionEstimationEngine, ExecutionHealthEngine, ContractorPerformanceEngine,
    ExecutionDriftDetectionEngine
)
from datetime import datetime, timedelta

@pytest.fixture
def sample_activities():
    now = datetime.now()
    return [
        SiteActivity(
            id="T1", name="Excavation", trade=TradeType.CIVIL,
            phase=ExecutionPhase.SITE_PREP, duration_days=5,
            status=MilestoneStatus.COMPLETED, labor_required={},
            end_date=(now - timedelta(days=2)).isoformat()
        ),
        SiteActivity(
            id="T2", name="Foundation", trade=TradeType.CIVIL,
            phase=ExecutionPhase.STRUCTURAL, duration_days=10,
            status=MilestoneStatus.IN_PROGRESS, labor_required={},
            end_date=(now - timedelta(days=1)).isoformat() # Past end date = DELAYED
        ),
        SiteActivity(
            id="T3", name="Framing", trade=TradeType.CIVIL,
            phase=ExecutionPhase.STRUCTURAL, duration_days=7,
            status=MilestoneStatus.PENDING, labor_required={},
            prerequisites=["T2"]
        )
    ]

def test_progress_tracking(sample_activities):
    engine = ProgressTrackingEngine()
    progress = engine.track_progress(sample_activities)
    assert progress["T1"].percentage_complete == 100.0
    assert progress["T2"].percentage_complete == 50.0

def test_milestone_completion(sample_activities):
    engine = MilestoneCompletionEngine()
    milestone = Milestone(
        id="M1", name="Site Prep", description="D", target_date="2026-06-01",
        required_tasks=["T1"]
    )
    assert engine.validate_milestone(milestone, sample_activities) is True
    
    milestone_structural = Milestone(
        id="M2", name="Structural", description="D", target_date="2026-06-01",
        required_tasks=["T2"]
    )
    assert engine.validate_milestone(milestone_structural, sample_activities) is False

def test_delay_detection(sample_activities):
    engine = DelayDetectionEngine()
    delays = engine.detect_delays(sample_activities)
    assert len(delays) >= 1
    assert any(d.source_task_id == "T2" for d in delays)

def test_site_status(sample_activities):
    engine = SiteStatusEngine()
    status = engine.aggregate_site_status(sample_activities)
    assert status["completion_ratio"] == 1/3
    assert TradeType.CIVIL in status["active_trades"]

def test_progress_forecast(sample_activities):
    engine = ProgressForecastEngine()
    delays = [DelayEvent(id="D1", source_task_id="T2", delay_days=5, reason="R", impact_level=RiskLevel.MEDIUM)]
    forecast = engine.forecast_completion(sample_activities, delays)
    assert isinstance(forecast, str)
    assert datetime.fromisoformat(forecast) > datetime.now()

def test_bottleneck_identification(sample_activities):
    engine = BottleneckIdentificationEngine()
    delays = [DelayEvent(id="D1", source_task_id="T2", delay_days=5, reason="R", impact_level=RiskLevel.MEDIUM)]
    bottlenecks = engine.identify_bottlenecks(sample_activities, delays)
    # T2 is prerequisite for T3. If we add more dependents, it would trigger.
    # Let's add more dependents to T2.
    sample_activities.append(SiteActivity(id="T4", name="MEP", trade=TradeType.ELECTRICAL, phase=ExecutionPhase.MEP_ROUGH_IN, duration_days=5, labor_required={}, prerequisites=["T2"]))
    sample_activities.append(SiteActivity(id="T5", name="Plumbing", trade=TradeType.PLUMBING, phase=ExecutionPhase.MEP_ROUGH_IN, duration_days=5, labor_required={}, prerequisites=["T2"]))
    
    bottlenecks_updated = engine.identify_bottlenecks(sample_activities, delays)
    assert len(bottlenecks_updated) >= 1
    assert bottlenecks_updated[0].severity == RiskLevel.HIGH

def test_completion_estimation(sample_activities):
    engine = CompletionEstimationEngine()
    percentage = engine.estimate_completion_percentage(sample_activities)
    # T1 (5 days) completed. Total days = 5 + 10 + 7 = 22.
    # 5/22 = 22.7%
    assert 22.0 < percentage < 23.0

def test_execution_health():
    engine = ExecutionHealthEngine()
    health = engine.calculate_health(50.0, 2)
    assert health.overall_score == 80.0
    assert health.status_label == "WARNING"

def test_contractor_performance():
    engine = ContractorPerformanceEngine()
    perf = engine.track_performance("C1", [])
    assert perf.contractor_id == "C1"
    assert perf.speed_rating > 0.8

def test_execution_drift():
    engine = ExecutionDriftDetectionEngine()
    drift = engine.detect_drift(50.0, 35.0)
    assert drift.variance == 15.0
    assert drift.is_critical is True
