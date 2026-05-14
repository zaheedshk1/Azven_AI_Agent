from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from .visualization.visualization_orchestrator import InteriorVisualizationOrchestrator
from .reports.presentation_generator import PresentationGenerator

router = APIRouter(prefix="/interior/visualization", tags=["Interior Visualization Intelligence"])
orchestrator = InteriorVisualizationOrchestrator()
generator = PresentationGenerator()

@router.post("/analyze")
async def analyze_visualization(room_type: str, style_name: str, elements: List[Dict[str, Any]]):
    """
    Performs full visualization and presentation analysis.
    """
    try:
        return orchestrator.analyze_presentation(room_type, style_name, elements)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/moodboard")
async def get_moodboard(style_name: str):
    """
    Returns a symbolic moodboard for a given style.
    """
    try:
        style_enum = orchestrator._parse_style(style_name)
        return orchestrator.moodboard.generate_moodboard(style_enum)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/materials")
async def evaluate_materials(materials: List[str]):
    """
    Evaluates material pairings for harmony and luxury.
    """
    try:
        return orchestrator.materials.evaluate_pairings(materials)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/lighting")
async def get_lighting_scenes(room_type: str, style_name: str):
    """
    Returns suggested lighting scenes for a room.
    """
    try:
        return orchestrator.lighting.generate_lighting_scenes(room_type, style_name)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/render-guidance")
async def get_render_guidance(elements: List[Dict[str, Any]], room_type: str):
    """
    Returns symbolic guidance for creating high-quality renders.
    """
    try:
        return orchestrator.render.generate_guidance(elements, room_type)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/presentation")
async def generate_presentation(project_id: str, room_type: str, style_name: str, elements: List[Dict[str, Any]]):
    """
    Generates a full client-ready presentation summary.
    """
    try:
        analysis = orchestrator.analyze_presentation(room_type, style_name, elements)
        analysis["room_type"] = room_type
        return generator.generate_summary(project_id, analysis)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_status():
    """Visualization system status."""
    return {
        "status": "ACTIVE",
        "engine": "Interior Visualization Intelligence",
        "version": "1.0.0"
    }
