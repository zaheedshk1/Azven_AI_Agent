from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.planning.agents.space_planner import SpacePlanner

router = APIRouter(prefix="/planning", tags=["planning"])
planner = SpacePlanner()

@router.post("/analyze")
async def analyze_plan(payload: Dict[str, Any]):
    """
    Performs full spatial analysis on a list of rooms.
    """
    project_id = payload.get("project_id", "UNKNOWN")
    rooms = payload.get("rooms", [])
    try:
        return planner.analyze_spatial_configuration(project_id, rooms)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/zones")
async def get_zones(payload: Dict[str, Any]):
    """
    Returns the functional zoning for the provided rooms.
    """
    rooms = payload.get("rooms", [])
    try:
        return planner.get_zoning_report(rooms)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/circulation")
async def analyze_circulation(payload: Dict[str, Any]):
    """
    Analyzes circulation paths and bottlenecks.
    """
    rooms = payload.get("rooms", [])
    try:
        from src.planning.models.room_model import Room
        rooms_obj = [Room(**r) for r in rooms]
        result = planner.orchestrator.circulation_engine.analyze_circulation(rooms_obj)
        return result.model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/privacy")
async def analyze_privacy(payload: Dict[str, Any]):
    """
    Detects privacy violations and noisy adjacencies.
    """
    rooms = payload.get("rooms", [])
    try:
        from src.planning.models.room_model import Room
        rooms_obj = [Room(**r) for r in rooms]
        violations = planner.orchestrator.zoning_engine.evaluate_zoning(rooms_obj)
        return {"violations": violations}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recommend")
async def get_recommendations(payload: Dict[str, Any]):
    """
    Generates planning recommendations.
    """
    rooms = payload.get("rooms", [])
    try:
        from src.planning.models.room_model import Room
        rooms_obj = [Room(**r) for r in rooms]
        recs = planner.orchestrator.adjacency_engine.get_recommendations(rooms_obj)
        return {"recommendations": recs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
