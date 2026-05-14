from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.vendor_ai.services.vendor_collaboration_service import VendorCollaborationService

router = APIRouter(prefix="/vendor/collaboration", tags=["vendor-collaboration"])
service = VendorCollaborationService()

@router.post("/orchestrate")
async def orchestrate_collaboration(data: Dict[str, Any]):
    try:
        return service.orchestrate_collaboration(
            data.get("session_id", "default_session"),
            data.get("context", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/site-readiness")
async def check_readiness(data: Dict[str, Any]):
    try:
        return service.check_site_readiness(
            data.get("site_id"),
            data.get("categories", []),
            data.get("site_status", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/escalate")
async def trigger_escalation(data: Dict[str, Any]):
    try:
        return service.trigger_escalation(
            data.get("session_id", "default_session"),
            data.get("reason"),
            data.get("severity"),
            data.get("impacted_items", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/analyze-risks")
async def analyze_risks(data: Dict[str, Any]):
    try:
        return service.analyze_risks(
            data.get("session_id", "default_session"),
            data.get("items", []),
            data.get("lead_times", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
