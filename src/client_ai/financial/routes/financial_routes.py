from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from ..services.financial_service import FinancialService
from ..models.financial_models import FinancialReasoningResponse

router = APIRouter(prefix="/client/financial", tags=["Financial Intelligence"])
financial_service = FinancialService()

@router.post("/analyze", response_model=FinancialReasoningResponse)
async def analyze_finances(client_data: Dict[str, Any]):
    try:
        return financial_service.analyze_client_finances(client_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/profile")
async def get_financial_profile(client_data: Dict[str, Any]):
    try:
        return financial_service.segmentation_engine.classify_client(client_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/conflicts")
async def get_financial_conflicts(client_data: Dict[str, Any]):
    try:
        profile = financial_service.segmentation_engine.classify_client(client_data)
        expectations = financial_service.expectation_engine.evaluate_expectations(client_data, profile.tier)
        selections = client_data.get("preferences", {}).get("materials", [])
        return financial_service.conflict_engine.detect_conflicts(profile.tier, expectations, selections)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/roi")
async def get_roi_analysis(client_data: Dict[str, Any]):
    try:
        profile = financial_service.segmentation_engine.classify_client(client_data)
        selections = client_data.get("preferences", {}).get("materials", [])
        return financial_service.roi_engine.analyze_roi(profile.tier, selections)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
