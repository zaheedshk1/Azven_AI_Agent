from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.autonomous_orchestrator import AutonomousOrchestrator
from .models.autonomous_models import UnifiedIntelligenceResult

router = APIRouter(prefix="/autonomous", tags=["Fully Autonomous Design Intelligence"])
orchestrator = AutonomousOrchestrator()

@router.post("/analyze", response_model=UnifiedIntelligenceResult)
async def analyze_autonomous(data: Dict[str, Any]):
    """Full-building autonomous architectural intelligence analysis."""
    try:
        return orchestrator.analyze(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize")
async def optimize_autonomous(data: Dict[str, Any]):
    """Alias for analyze, focused on optimization synthesis."""
    return await analyze_autonomous(data)

@router.post("/coordinate")
async def coordinate_autonomous(data: Dict[str, Any]):
    """Alias for analyze, focused on multi-domain coordination."""
    return await analyze_autonomous(data)

@router.post("/validate")
async def validate_autonomous(data: Dict[str, Any]):
    """Alias for analyze, focused on compliance unification."""
    return await analyze_autonomous(data)

@router.get("/status")
async def get_autonomous_status():
    """Autonomous platform status and capabilities."""
    return orchestrator.get_status()

@router.get("/project/{project_id}")
async def get_autonomous_project(project_id: str):
    """Retrieves autonomous memory for a specific project."""
    # Simplified lookup
    return {"project_id": project_id, "status": "Retrieved from Autonomous Memory"}
