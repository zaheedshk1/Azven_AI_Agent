from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.bim_coordination_orchestrator import BIMCoordinationOrchestrator

router = APIRouter(prefix="/bim/coordination", tags=["BIM Coordination AI"])
orchestrator = BIMCoordinationOrchestrator()

@router.post("/analyze")
async def analyze_bim_coordination(data: Dict[str, Any]):
    """Full BIM inter-system coordination analysis."""
    try:
        ifc_data = data.get("ifc_data", {})
        return orchestrator.analyze_coordination(ifc_data).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/clashes")
async def detect_bim_clashes(data: Dict[str, Any]):
    """Targeted symbolic clash detection."""
    try:
        ifc_data = data.get("ifc_data", {})
        result = orchestrator.analyze_coordination(ifc_data)
        return {"clashes": [c.model_dump() for c in result.clashes]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/mep")
async def coordinate_bim_mep(data: Dict[str, Any]):
    """Targeted MEP system coordination."""
    try:
        ifc_data = data.get("ifc_data", {})
        result = orchestrator.analyze_coordination(ifc_data)
        mep_conflicts = [c.model_dump() for c in result.system_conflicts if any(s in ["HVAC", "PLUMBING", "ELECTRICAL"] for s in c.involved_systems)]
        return {"mep_conflicts": mep_conflicts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/fire")
async def coordinate_bim_fire(data: Dict[str, Any]):
    """Targeted fire safety coordination."""
    try:
        ifc_data = data.get("ifc_data", {})
        result = orchestrator.analyze_coordination(ifc_data)
        fire_conflicts = [c.model_dump() for c in result.system_conflicts if "FIRE_SAFETY" in c.involved_systems]
        return {"fire_coordination_conflicts": fire_conflicts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/accessibility")
async def coordinate_bim_accessibility(data: Dict[str, Any]):
    """Targeted accessibility coordination."""
    try:
        ifc_data = data.get("ifc_data", {})
        result = orchestrator.analyze_coordination(ifc_data)
        acc_conflicts = [c.model_dump() for c in result.system_conflicts if "ACCESSIBILITY" in c.involved_systems]
        return {"accessibility_conflicts": acc_conflicts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/vertical")
async def analyze_bim_vertical(data: Dict[str, Any]):
    """Targeted vertical service routing analysis."""
    try:
        ifc_data = data.get("ifc_data", {})
        result = orchestrator.analyze_coordination(ifc_data)
        return {"vertical_routing_results": [r.model_dump() for r in result.vertical_routing]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_coordination_status():
    """BIM Coordination engine status."""
    return {"status": "BIM Coordination AI Active", "domain": "bim", "version": "1.0.0"}
