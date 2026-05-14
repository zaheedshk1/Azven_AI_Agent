from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.vendor_ai.services.procurement_workflow_service import ProcurementWorkflowService

router = APIRouter(prefix="/vendor/workflow", tags=["vendor-workflow"])
service = ProcurementWorkflowService()

@router.post("/analyze")
async def analyze_workflow(context: Dict[str, Any]):
    try:
        return service.analyze_full_workflow(context)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/dependencies")
async def get_dependencies(items: List[Dict[str, Any]]):
    try:
        return service.get_dependencies(items)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/delay-impact")
async def analyze_delay(data: Dict[str, Any]):
    try:
        return service.analyze_delay(
            data.get("delayed_item_id"),
            data.get("delay_days"),
            data.get("items", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/orchestrate")
async def orchestrate_workflow(context: Dict[str, Any]):
    try:
        return service.analyze_full_workflow(context)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
