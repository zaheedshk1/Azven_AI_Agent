from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.three_d_orchestrator import ThreeDOrchestrator

router = APIRouter(prefix="/spatial3d", tags=["3D Spatial Reasoning"])
orchestrator = ThreeDOrchestrator()

@router.post("/analyze")
async def analyze_3d_spatial(data: Dict[str, Any]):
    """Full 2D to 3D symbolic spatial analysis."""
    try:
        return orchestrator.analyze_3d(data).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/volume")
async def analyze_volume(data: Dict[str, Any]):
    """Targeted volumetric analysis."""
    try:
        elements = data.get("elements", [])
        return orchestrator.volume.analyze_volume(elements).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/elevation")
async def analyze_elevation(data: Dict[str, Any]):
    """Targeted elevation and height profile analysis."""
    try:
        elements = data.get("elements", [])
        profiles = orchestrator.elevation.generate_profiles(elements)
        return {"height_profiles": [p.model_dump() for p in profiles]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/connectivity")
async def analyze_connectivity(data: Dict[str, Any]):
    """Targeted vertical connectivity analysis."""
    try:
        connections = data.get("connections", [])
        results = orchestrator.connectivity.analyze_connectivity(connections)
        return {"vertical_connections": [c.model_dump() for c in results]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_3d_status():
    """3D Spatial engine status."""
    return {"status": "3D Spatial Reasoning Engine Active", "domain": "spatial", "version": "1.0.0"}
