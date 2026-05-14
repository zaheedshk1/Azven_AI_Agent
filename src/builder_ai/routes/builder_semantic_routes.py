from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.builder_ai.services.builder_semantic_service import BuilderSemanticService
from src.builder_ai.models.builder_models import (
    SiteActivity, Milestone, ExecutionDependency, LaborCrew, LaborAssignment, 
    SiteZoneCongestion, SiteDelivery, StagingZone, UnloadingSlot, SiteInventory, 
    SurfaceCondition, InstallationEnvironment, OptimizationTarget, ExecutionConflict, ExecutionBottleneck
)

router = APIRouter(prefix="/builder", tags=["builder-sequencing-workforce-logistics-installation"])
service = BuilderSemanticService()

@router.get("/ontology/analyze")
async def analyze_ontology():
    try:
        return service.analyze_execution_ontology()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize/execution")
async def optimize_execution(activities: List[SiteActivity], target: OptimizationTarget = OptimizationTarget.DURATION):
    """Provides holistic execution optimization and advisory."""
    try:
        return service.analyze_execution_optimization(activities, target)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/conflicts/resolve")
async def resolve_conflicts(conflicts: List[ExecutionConflict]):
    """Resolves active site execution conflicts."""
    try:
        return service.resolve_execution_conflicts(conflicts)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/labor/recommend")
async def recommend_labor(bottlenecks: List[ExecutionBottleneck], crews: List[LaborCrew]):
    """Recommends workforce changes."""
    try:
        return service.recommend_labor_adjustments(bottlenecks, crews)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/progress/analyze")
async def analyze_progress(activities: List[SiteActivity] = Body(...)):
    """Provides comprehensive execution monitoring intelligence."""
    try:
        return service.analyze_execution_progress(activities)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/activity/analyze")
async def analyze_activity(data: Dict[str, Any]):
    try:
        return service.analyze_site_activity(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/installation/analyze")
async def analyze_installation(
    task: SiteActivity, 
    condition: SurfaceCondition, 
    env: InstallationEnvironment, 
    tools: List[str]
):
    """Provides comprehensive installation intelligence."""
    try:
        return service.analyze_installation(task, condition, env, tools)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sequencing/analyze")
async def analyze_sequencing(tasks: List[SiteActivity] = Body(...)):
    """Analyzes construction sequencing and dependencies."""
    try:
        return service.analyze_sequencing(tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/labor/analyze")
async def analyze_labor(
    crews: List[LaborCrew], 
    tasks: List[SiteActivity], 
    assignments: List[LaborAssignment]
):
    """Provides comprehensive workforce orchestration intelligence."""
    try:
        return service.analyze_workforce(crews, tasks, assignments)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/logistics/analyze")
async def analyze_logistics(
    deliveries: List[SiteDelivery],
    zones: List[StagingZone],
    slots: List[UnloadingSlot]
):
    """Provides comprehensive site logistics intelligence."""
    try:
        return service.analyze_site_logistics(deliveries, zones, slots)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/logistics/delivery/schedule")
async def schedule_delivery(delivery: SiteDelivery, site_ready_date: str):
    """Schedules a site delivery based on readiness."""
    try:
        return service.schedule_site_delivery(delivery, site_ready_date)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/logistics/staging/ready")
async def analyze_staging_ready(task: SiteActivity, inventory: List[SiteInventory]):
    """Analyzes if staging is ready for task installation."""
    try:
        return service.analyze_staging_readiness(task, inventory)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/labor/allocate")
async def allocate_labor(tasks: List[SiteActivity], crews: List[LaborCrew]):
    """Allocates labor based on site requirements."""
    try:
        return service.allocate_labor(tasks, crews)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/site/congestion")
async def analyze_congestion(zones: List[SiteZoneCongestion]):
    """Analyzes site for congestion risks."""
    try:
        return service.analyze_site_congestion(zones)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/workforce/optimize")
async def optimize_workforce(assignments: List[LaborAssignment]):
    """Optimizes labor deployment to reduce delays."""
    try:
        return service.optimize_workforce_deployment(assignments)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/delay/forecast")
async def forecast_delay(
    task_id: str, 
    delay_days: int, 
    tasks: List[SiteActivity], 
    dependencies: List[ExecutionDependency]
):
    """Forecasts impact of a delay in a specific task."""
    try:
        return service.forecast_delay(task_id, delay_days, tasks, dependencies)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sequence/optimize")
async def optimize_sequence(tasks: List[SiteActivity] = Body(...)):
    """Optimizes the construction sequence."""
    try:
        return service.optimize_workflow(tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/milestones/update")
async def update_milestones(milestones: List[Milestone], tasks: List[SiteActivity]):
    """Updates status for all milestones based on activity progress."""
    try:
        return service.update_milestones(milestones, tasks)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/dependencies")
async def get_dependencies(activities: List[str]):
    try:
        return service.get_dependencies(activities)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/contractor/profile")
async def profile_contractor(data: Dict[str, Any]):
    try:
        return service.profile_contractor(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/dashboard/live")
async def get_dashboard_live(session_id: str = "default"):
    """Returns a comprehensive live dashboard snapshot."""
    try:
        return service.get_dashboard_live(session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/progress/zones")
async def get_progress_zones(session_id: str = "default"):
    """Returns zone-based progress tracking."""
    try:
        # Mocking for demo
        return {
            "zones": [
                {"id": "Z1", "name": "Zone A (Ground Floor)", "completion": 75},
                {"id": "Z2", "name": "Zone B (First Floor)", "completion": 30}
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/workflow/timeline")
async def get_workflow_timeline(session_id: str = "default"):
    """Returns the full workflow timeline."""
    try:
        # Reusing service logic with dummy data for demo
        activities = [
            SiteActivity(id="A1", name="Foundation", trade=TradeType.CIVIL, phase=ExecutionPhase.STRUCTURAL, duration_days=10, labor_required={}),
            SiteActivity(id="A2", name="Columns", trade=TradeType.CIVIL, phase=ExecutionPhase.STRUCTURAL, duration_days=5, labor_required={}, prerequisites=["A1"])
        ]
        return service.analyze_sequencing(activities)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/contractors/status")
async def get_contractors_status(session_id: str = "default"):
    """Returns real-time contractor coordination status."""
    try:
        # Mocking for demo
        return {
            "active_contractors": [
                {"id": "C1", "name": "Apex Civil", "trade": "CIVIL", "status": "ON_SITE", "efficiency": 0.9},
                {"id": "C2", "name": "Volt MEP", "trade": "ELECTRICAL", "status": "PENDING", "efficiency": 1.0}
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommendations/live")
async def get_recommendations_live(session_id: str = "default"):
    """Returns live AI advisor recommendations."""
    try:
        return {
            "recommendations": [
                {"id": "R1", "type": "LABOR", "message": "Increase civil crew in Zone A to recover 2 days delay."},
                {"id": "R2", "type": "LOGISTICS", "message": "Reschedule cement delivery to avoid weekend congestion."}
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/alerts/live")
async def get_alerts_live(session_id: str = "default"):
    """Returns live critical construction alerts."""
    try:
        return {
            "alerts": [
                {"id": "AL1", "severity": "HIGH", "message": "Concrete curing delayed due to humidity in Zone B."},
                {"id": "AL2", "severity": "MEDIUM", "message": "Labor shortage reported for MEP team."}
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
