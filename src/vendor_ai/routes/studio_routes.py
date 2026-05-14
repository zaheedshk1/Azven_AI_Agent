from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from src.vendor_ai.services.vendor_studio_service import VendorStudioService

router = APIRouter(prefix="/vendor/studio", tags=["vendor-studio"])
service = VendorStudioService()

@router.post("/dashboard")
async def get_dashboard(data: Dict[str, Any]):
    try:
        return service.get_dashboard_data(
            data.get("session_id", "default"),
            data.get("context", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recommendations")
async def get_recommendations(data: Dict[str, Any]):
    try:
        return service.get_recommendations(
            data.get("session_id", "default"),
            data.get("context", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/inventory")
async def get_inventory(data: Dict[str, Any]):
    try:
        return service.get_inventory_status(
            data.get("session_id", "default"),
            data.get("items", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
