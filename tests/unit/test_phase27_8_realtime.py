import pytest
from src.builder_ai.models.builder_models import (
    SiteEvent, SiteEventType, RealTimeAlert, LiveSiteStatus,
    RiskLevel, TradeType, MilestoneStatus, SiteActivity, LaborCrew,
    ExecutionProgress, ExecutionPhase
)
from src.builder_ai.semantics.realtime_engines import (
    RealTimeSiteMonitoringEngine, LiveExecutionTrackingEngine,
    RealTimeLaborCoordinationEngine, DelayAlertBroadcastEngine,
    SiteHealthMonitoringEngine
)
import uuid
from datetime import datetime

@pytest.fixture
def sample_activities():
    return [
        SiteActivity(id="T1", name="A", trade=TradeType.CIVIL, phase=ExecutionPhase.STRUCTURAL, duration_days=5, status=MilestoneStatus.IN_PROGRESS, labor_required={}),
        SiteActivity(id="T2", name="B", trade=TradeType.ELECTRICAL, phase=ExecutionPhase.MEP_ROUGH_IN, duration_days=3, status=MilestoneStatus.PENDING, labor_required={})
    ]

@pytest.fixture
def sample_crews():
    return [
        LaborCrew(id="C1", name="Team A", trade=TradeType.CIVIL, supervisor_id="S1", members_count=5, skill_distribution={}, current_task_id="T1")
    ]

def test_realtime_site_monitoring(sample_activities, sample_crews):
    engine = RealTimeSiteMonitoringEngine()
    status = engine.monitor_site(sample_activities, sample_crews)
    assert status.active_crew_count == 1
    assert "T1" in status.active_task_ids
    assert status.overall_health == "STABLE"

def test_live_execution_tracking():
    engine = LiveExecutionTrackingEngine()
    event = SiteEvent(
        id="E1", type=SiteEventType.TASK_PROGRESS_UPDATE, 
        source_id="T1", details={"new_percentage": 75.0}
    )
    progress = ExecutionProgress(task_id="T1", percentage_complete=50.0, status=MilestoneStatus.IN_PROGRESS)
    updated = engine.track_execution(event, progress)
    assert updated.percentage_complete == 75.0

def test_realtime_labor_coordination(sample_crews):
    engine = RealTimeLaborCoordinationEngine()
    event = SiteEvent(id="E1", type=SiteEventType.LABOR_CHECK_OUT, source_id="C1", details={})
    alerts = engine.coordinate_labor_live(event, sample_crews)
    assert len(alerts) == 1
    assert "checked out" in alerts[0].message

def test_delay_alert_broadcasting():
    engine = DelayAlertBroadcastEngine()
    event = SiteEvent(
        id="E1", type=SiteEventType.DELAY_FLAGGED, 
        source_id="T1", details={"reason": "Material shortage"}
    )
    alert = engine.broadcast_delay(event)
    assert alert.severity == RiskLevel.HIGH
    assert "Material shortage" in alert.message

def test_site_health_live():
    engine = SiteHealthMonitoringEngine()
    events = [
        SiteEvent(id="E1", type=SiteEventType.DELAY_FLAGGED, source_id="T1", details={}),
        SiteEvent(id="E2", type=SiteEventType.SAFETY_INCIDENT, source_id="Z1", details={})
    ]
    health = engine.analyze_health_live(events)
    assert health == "WARNING"
    
    # Add more critical events
    events.extend([
        SiteEvent(id="E3", type=SiteEventType.DELAY_FLAGGED, source_id="T2", details={}),
        SiteEvent(id="E4", type=SiteEventType.DELAY_FLAGGED, source_id="T3", details={})
    ])
    health_crit = engine.analyze_health_live(events)
    assert health_crit == "CRITICAL"
