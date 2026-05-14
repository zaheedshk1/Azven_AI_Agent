from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from src.client_ai.spatial.services.spatial_requirement_service import spatial_requirement_service

router = APIRouter(prefix="/client/spatial", tags=["Lifestyle-to-Space Conversion"])

@router.post("/analyze")
async def analyze_spatial_needs(data: Dict[str, Any]):
    """
    Analyzes spatial requirements, zoning, and circulation based on client intelligence.
    """
    try:
        return spatial_requirement_service.analyze_spatial_needs(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/zoning")
async def get_zoning_plan(data: Dict[str, Any]):
    """
    Infers zoning plan and hierarchy.
    """
    try:
        profile = data.get("profile", {})
        intents = data.get("intents", [])
        return spatial_requirement_service.zoning_engine.infer_zoning(profile, intents)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sizing")
async def get_room_sizing(data: Dict[str, Any]):
    """
    Calculates room sizing recommendations.
    """
    try:
        profile = data.get("profile", {})
        intents = data.get("intents", [])
        return spatial_requirement_service.sizing_engine.calculate_sizes(profile, intents)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
