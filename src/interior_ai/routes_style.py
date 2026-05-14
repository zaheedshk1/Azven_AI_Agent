from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any, Optional
from .services.style_intelligence_service import StyleIntelligenceService
from .ontology.style_types import InteriorStyle
from .models.theme_models import ThemeValidationReport

router = APIRouter(prefix="/interior/style", tags=["Interior Style Intelligence"])
service = StyleIntelligenceService()

@router.post("/analyze")
async def analyze_style(elements: List[Dict[str, Any]]):
    """
    Analyzes the style, mood, and luxury score of a given set of interior elements.
    """
    try:
        return service.analyze_style(elements)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/validate")
async def validate_style(style_target: InteriorStyle, elements: List[Dict[str, Any]]):
    """
    Validates if the provided elements are consistent with the target style.
    """
    try:
        return service.validate_theme(style_target, elements)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recommend")
async def recommend_style(room_type: str, style_target: InteriorStyle):
    """
    Generates style-specific recommendations for a room.
    """
    try:
        return service.get_recommendations(room_type, style_target)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/materials")
async def get_material_pairing(material_id: str):
    """
    Returns material pairing intelligence and compatibility.
    """
    try:
        return service.get_material_pairing(material_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/catalog")
async def get_style_catalog():
    """
    Returns the full symbolic style catalog.
    """
    try:
        return service.get_style_catalog()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_style_status():
    """
    Returns the status of the Style & Theme Intelligence Engine.
    """
    return {
        "status": "ACTIVE",
        "engine": "Interior Style Intelligence Engine",
        "version": "1.0.0",
        "supported_styles": [s.value for s in InteriorStyle]
    }
