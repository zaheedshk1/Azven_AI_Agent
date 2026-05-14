from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List
from .geometry.geometry_orchestrator import GeometryOrchestrator

router = APIRouter(prefix="/geometry", tags=["Geometry Intelligence"])
orchestrator = GeometryOrchestrator()

@router.post("/analyze")
async def analyze_geometry(data: Dict[str, Any]):
    """Full geometric structure analysis."""
    try:
        return orchestrator.analyze_spatial_structure(data).dict()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/intersections")
async def analyze_intersections(data: Dict[str, Any]):
    """Wall intersection and junction detection."""
    try:
        walls = data.get("walls", [])
        junctions = orchestrator.intersection.calculate_junctions(walls)
        return {"junctions": junctions, "count": len(junctions)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/rooms")
async def reconstruct_rooms(data: Dict[str, Any]):
    """Room boundary reconstruction from walls."""
    try:
        walls = data.get("walls", [])
        rooms = orchestrator.reconstruction.reconstruct_rooms(walls)
        return {
            "rooms": [list(r.exterior.coords) for r in rooms],
            "count": len(rooms)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/topology")
async def analyze_topology(data: Dict[str, Any]):
    """Spatial topology graph analysis."""
    try:
        # Re-using analyze_spatial_structure for full topology context
        result = orchestrator.analyze_spatial_structure(data)
        return {"topology": [t.dict() for t in result.topology]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/clashes")
async def detect_clashes(data: Dict[str, Any]):
    """Deterministic geometric clash detection."""
    try:
        # Expecting elements with geometry or full spatial data
        raw_walls = data.get("walls", [])
        room_polygons = orchestrator.reconstruction.reconstruct_rooms(raw_walls)
        elements = [{"id": f"ROOM_{i}", "geometry": p} for i, p in enumerate(room_polygons)]
        clashes = orchestrator.clash_detector.detect_clashes(elements)
        return {"clashes": clashes, "count": len(clashes)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/normalize")
async def normalize_geometry(data: Dict[str, Any]):
    """Geometry normalization and coordinate cleanup."""
    try:
        points = data.get("points", [])
        normalized = orchestrator.normalization.standardize_coordinates(points)
        return {"normalized_points": normalized}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_geometry_status():
    """Geometry engine status."""
    return {
        "status": "Geometry Intelligence Engine Active",
        "version": "2.0.0",
        "engine": "Shapely/NetworkX",
        "precision": orchestrator.tolerance
    }
