from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List
from .engine.planning_orchestrator import PlanningOrchestrator

router = APIRouter(prefix="/planning", tags=["Autonomous Task Planning"])
orchestrator = PlanningOrchestrator()

@router.post("/analyze")
async def analyze_planning(data: Dict[str, Any]):
    """Analyzes a set of tasks and dependencies to generate a plan."""
    try:
        tasks = data.get("tasks", [])
        dependencies = data.get("dependencies", {})
        return orchestrator.create_plan(tasks, dependencies)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/workflow")
async def schedule_workflow(data: Dict[str, Any]):
    """Alias for analyze, focused on workflow generation."""
    return await analyze_planning(data)

@router.post("/schedule")
async def get_schedule(data: Dict[str, Any]):
    """Alias for analyze, focused on scheduling."""
    return await analyze_planning(data)

@router.post("/parallel")
async def analyze_parallelism(data: Dict[str, Any]):
    """Targeted analysis of parallel execution possibilities."""
    result = await analyze_planning(data)
    if "plan" in result:
        return {"steps": result["plan"]["steps"]}
    return result

@router.post("/validate")
async def validate_workflow(data: Dict[str, Any]):
    """Targeted validation of task dependencies."""
    result = await analyze_planning(data)
    return {"is_valid": result.get("is_valid", False), "errors": result.get("error", [])}

@router.get("/status")
async def get_planning_status():
    """Planning engine status and capabilities."""
    return orchestrator.get_status()

@router.get("/trace/{trace_id}")
async def get_planning_trace(trace_id: str):
    """Retrieves a specific planning trace."""
    return orchestrator.get_trace(trace_id)
