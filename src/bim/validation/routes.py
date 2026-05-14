from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.bim_validation_orchestrator import BIMValidationOrchestrator

router = APIRouter(prefix="/bim/validate", tags=["BIM Validation"])
orchestrator = BIMValidationOrchestrator()

@router.post("")
async def validate_bim_model(data: Dict[str, Any]):
    """Full BIM compliance validation."""
    try:
        ifc_data = data.get("ifc_data", {})
        jurisdiction = data.get("jurisdiction", "GLOBAL")
        occupancy_type = data.get("occupancy_type", "RESIDENTIAL")
        return orchestrator.validate_bim(ifc_data, jurisdiction, occupancy_type).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/fire")
async def validate_bim_fire(data: Dict[str, Any]):
    """Targeted BIM fire safety validation."""
    try:
        ifc_data = data.get("ifc_data", {})
        result = orchestrator.validate_bim(ifc_data)
        # Filter for fire safety violations
        fire_violations = [v.model_dump() for v in result.violations if "FIRE" in v.rule_id or "EGRESS" in v.rule_id]
        return {"fire_safety_violations": fire_violations}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/accessibility")
async def validate_bim_accessibility(data: Dict[str, Any]):
    """Targeted BIM accessibility validation."""
    try:
        ifc_data = data.get("ifc_data", {})
        result = orchestrator.validate_bim(ifc_data)
        # Filter for accessibility violations
        acc_violations = [v.model_dump() for v in result.violations if "ACC" in v.violation_id or "BARRIER" in v.rule_id]
        return {"accessibility_violations": acc_violations}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_validation_status():
    """BIM Validation engine status."""
    return {"status": "BIM Rule Validation Engine Active", "domain": "bim", "version": "1.0.0"}
