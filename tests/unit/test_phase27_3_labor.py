import pytest
from src.builder_ai.models.builder_models import (
    TradeType, LaborCategory, SiteActivity, ExecutionPhase, 
    LaborCrew, LaborAssignment, MilestoneStatus, SiteZoneCongestion,
    ShiftSchedule, ShiftType
)
from src.builder_ai.semantics.labor_engines import (
    LaborCoordinationEngine, WorkforceAllocationEngine,
    SiteWorkloadBalancer, CrewDependencyEngine,
    ProductivityForecastEngine, SiteCongestionEngine
)
import uuid

@pytest.fixture
def sample_crews():
    return [
        LaborCrew(
            id="C1", name="Civil Team A", trade=TradeType.CIVIL,
            supervisor_id="S1", members_count=5, 
            skill_distribution={LaborCategory.SKILLED: 2, LaborCategory.HELPER: 3}
        ),
        LaborCrew(
            id="C2", name="Elec Team B", trade=TradeType.ELECTRICAL,
            supervisor_id="S2", members_count=3,
            skill_distribution={LaborCategory.SKILLED: 1, LaborCategory.HELPER: 2}
        )
    ]

@pytest.fixture
def sample_tasks():
    return [
        SiteActivity(
            id="T1", name="Wall Construction", trade=TradeType.CIVIL,
            phase=ExecutionPhase.STRUCTURAL, duration_days=5,
            labor_required={LaborCategory.SKILLED: 1, LaborCategory.HELPER: 2}
        ),
        SiteActivity(
            id="T2", name="Wiring", trade=TradeType.ELECTRICAL,
            phase=ExecutionPhase.MEP_ROUGH_IN, duration_days=3,
            labor_required={LaborCategory.SKILLED: 1},
            prerequisites=["T1"]
        )
    ]

def test_workforce_allocation(sample_tasks, sample_crews):
    engine = WorkforceAllocationEngine()
    assignments = engine.allocate_workforce(sample_tasks, sample_crews)
    
    assert len(assignments) == 2
    assert assignments[0].crew_id == "C1"
    assert assignments[0].task_id == "T1"
    assert assignments[1].crew_id == "C2"

def test_labor_coordination(sample_crews, sample_tasks):
    engine = LaborCoordinationEngine()
    coordination = engine.coordinate_trades(sample_crews, sample_tasks)
    
    assert "T1" in coordination
    assert coordination["T1"]["assigned_crews"] == ["C1"]
    assert coordination["T2"]["assigned_crews"] == ["C2"]

def test_workload_balancing(sample_crews):
    engine = SiteWorkloadBalancer()
    assignments = [
        LaborAssignment(
            id="A1", task_id="T1", crew_id="C1", shift_id="S1", 
            assignment_date="2026-06-01", estimated_duration_hours=70
        )
    ]
    utilization = engine.balance_workload(sample_crews, assignments)
    
    assert utilization["C1"]["status"] == "OVERLOADED"
    assert utilization["C2"]["status"] == "UNDERUTILIZED"

def test_crew_dependency(sample_tasks):
    engine = CrewDependencyEngine()
    assignments = [
        LaborAssignment(id="A1", task_id="T2", crew_id="C2", shift_id="S1", assignment_date="X", estimated_duration_hours=10)
    ]
    # T2 depends on T1, T1 is PENDING (default)
    blockers = engine.detect_crew_blockers(assignments, sample_tasks)
    
    assert "C2" in blockers
    assert "Wall Construction" in blockers["C2"]

def test_productivity_forecast(sample_tasks):
    engine = ProductivityForecastEngine()
    forecasts = engine.forecast_productivity(sample_tasks, [])
    
    assert len(forecasts) == 2
    assert forecasts[0].task_id == "T1"
    assert forecasts[0].expected_completion_rate == 1.0

def test_site_congestion():
    engine = SiteCongestionEngine()
    zones = [
        SiteZoneCongestion(
            zone_id="ZONE_A", current_crew_count=5, max_safe_capacity=4,
            congestion_level=0.9, active_trades=[TradeType.CIVIL]
        )
    ]
    risks = engine.analyze_congestion(zones)
    
    assert len(risks["congestion_risks"]) == 1
    assert risks["congestion_risks"][0]["zone_id"] == "ZONE_A"
    assert risks["congestion_risks"][0]["level"] == "CRITICAL"
