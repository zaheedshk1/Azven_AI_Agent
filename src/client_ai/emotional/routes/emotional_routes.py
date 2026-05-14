from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from ..services.emotional_service import EmotionalService
from ..models.emotional_models import EmotionalAnalysisResponse

router = APIRouter(prefix="/client/emotional", tags=["Emotional Intelligence"])
emotional_service = EmotionalService()

@router.post("/analyze", response_model=EmotionalAnalysisResponse)
async def analyze_emotional_intent(payload: Dict[str, Any]):
    """
    Performs full emotional and psychological analysis of client intent and spatial data.
    """
    try:
        client_data = payload.get("client_data", {})
        spatial_data = payload.get("spatial_data", {})
        return emotional_service.analyze_emotional_intent(client_data, spatial_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/profile")
async def get_emotional_profile(payload: Dict[str, Any]):
    try:
        client_data = payload.get("client_data", {})
        spatial_data = payload.get("spatial_data", {})
        response = emotional_service.analyze_emotional_intent(client_data, spatial_data)
        return response.profile
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/comfort")
async def get_comfort_analysis(spatial_data: Dict[str, Any]):
    try:
        return emotional_service.comfort_engine.evaluate_comfort(spatial_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/wellness")
async def get_wellness_inference(payload: Dict[str, Any]):
    try:
        client_input = payload.get("description", "")
        health_data = payload.get("health", {})
        return emotional_service.wellness_engine.infer_wellness(client_input, health_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
