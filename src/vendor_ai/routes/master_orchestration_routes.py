from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from src.vendor_ai.services.vendor_master_service import VendorMasterCoordinationService

router = APIRouter(prefix="/vendor/orchestration", tags=["vendor-master-orchestration"])
service = VendorMasterCoordinationService()

@router.post("/orchestrate")
async def orchestrate_master(data: Dict[str, Any]):
    try:
        return service.orchestrate_master(
            data.get("session_id", "default_master"),
            data.get("context", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/budget-propagate")
async def propagate_budget(data: Dict[str, Any]):
    try:
        return service.propagate_budget(
            data.get("session_id", "default_master"),
            data.get("total_budget"),
            data.get("allocations", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/material-sync")
async def sync_material(data: Dict[str, Any]):
    try:
        return service.sync_material(
            data.get("session_id", "default_master"),
            data.get("material_id"),
            data.get("updates", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
