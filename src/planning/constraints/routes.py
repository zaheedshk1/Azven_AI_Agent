from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.planning.constraints.engine.constraint_orchestrator import ConstraintOrchestrator

router = APIRouter(prefix="/constraints", tags=["constraints"])
orchestrator = ConstraintOrchestrator()

@router.post("/dimensions")
async def check_dimensions(payload: Dict[str, Any]):
    dims = payload.get("dimensions", {})
    return orchestrator.dim_engine.validate_dimensions(dims)

@router.post("/occupancy")
async def check_occupancy(payload: Dict[str, Any]):
    rooms = payload.get("rooms", [])
    return orchestrator.occ_engine.evaluate_occupancy(rooms)

@router.post("/accessibility")
async def check_accessibility(payload: Dict[str, Any]):
    data = payload.get("accessibility", {})
    return orchestrator.acc_engine.validate_accessibility(data)

@router.post("/egress")
async def check_egress(payload: Dict[str, Any]):
    data = payload.get("egress", {})
    return orchestrator.egress_engine.analyze_egress(data)

@router.post("/compliance")
async def check_compliance(payload: Dict[str, Any]):
    project_id = payload.get("project_id", "UNKNOWN")
    data = payload.get("data", {})
    return orchestrator.evaluate_compliance(project_id, data)
