from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List
from .engine.constraint_orchestrator import ConstraintOrchestrator
from .models.constraint_models import SpatialConflict, ClearanceViolation

router = APIRouter(prefix="/constraints", tags=["Spatial Constraints"])
orchestrator = ConstraintOrchestrator()

@router.post("/analyze")
async def analyze_constraints(data: Dict[str, Any]):
    """Full spatial constraint analysis and resolution."""
    try:
        return orchestrator.analyze_constraints(data).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/resolve")
async def resolve_conflicts(data: Dict[str, Any]):
    """Targeted conflict resolution generation."""
    try:
        conflicts_raw = data.get("conflicts", [])
        clearances_raw = data.get("clearances", [])
        
        conflicts = [SpatialConflict(**c) for c in conflicts_raw]
        clearances = [ClearanceViolation(**v) for v in clearances_raw]
        
        resolutions = orchestrator.resolver.resolve(conflicts, clearances)
        return {"resolutions": [r.model_dump() for r in resolutions]}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid input data: {str(e)}")

@router.post("/clearance")
async def check_clearance(data: Dict[str, Any]):
    """Targeted clearance validation."""
    elements = data.get("elements", [])
    return {"violations": [v.model_dump() for v in orchestrator.clearance.check_clearances(elements)]}

@router.post("/zoning")
async def check_zoning_constraints(data: Dict[str, Any]):
    """Targeted zoning constraint detection."""
    relationships = data.get("relationships", [])
    return {"zoning_conflicts": [z.model_dump() for z in orchestrator.zoning.check_zoning(relationships)]}

@router.get("/status")
async def get_constraint_status():
    """Constraint engine status."""
    return {"status": "Constraint Solver Active", "domain": "spatial", "version": "1.0.0"}
