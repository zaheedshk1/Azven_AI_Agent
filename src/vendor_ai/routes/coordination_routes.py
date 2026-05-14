from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.vendor_ai.services.vendor_coordination_service import VendorCoordinationService

router = APIRouter(prefix="/vendor/coordination", tags=["vendor-coordination"])
service = VendorCoordinationService()

@router.post("/orchestrate")
async def orchestrate_coordination(data: Dict[str, Any]):
    try:
        return service.orchestrate_full_coordination(
            data.get("session_id", "default_session"),
            data.get("context", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/synchronize")
async def synchronize_state(data: Dict[str, Any]):
    try:
        return service.synchronize_state(
            data.get("session_id", "default_session"),
            data.get("items", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize")
async def optimize_procurement(data: Dict[str, Any]):
    try:
        return service.optimize_procurement(
            data.get("session_id", "default_session"),
            data.get("items", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/consensus")
async def get_consensus(data: Dict[str, Any]):
    try:
        return service.get_consensus(
            data.get("item_id"),
            data.get("feedback", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
