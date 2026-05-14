from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List
from .services.interior_semantic_service import InteriorSemanticService
from .ontology.room_types import RoomType

router = APIRouter(prefix="/interior/semantic", tags=["Interior Semantic AI"])
service = InteriorSemanticService()

@router.post("/analyze")
async def analyze_design(data: Dict[str, Any]):
    """Performs full semantic analysis of an interior design."""
    try:
        session_id = data.get("session_id", "DEFAULT")
        geometry = data.get("geometry", {})
        topology = data.get("topology", [])
        
        analysis = service.analyze_session(session_id, geometry, topology)
        return {"success": True, "data": analysis.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/classify")
async def classify_rooms(data: Dict[str, Any]):
    """Classifies rooms based on provided geometry and topology."""
    try:
        room_id = data.get("room_id")
        geometry = data.get("geometry", {})
        topology = data.get("topology", [])
        
        if not room_id:
            raise HTTPException(status_code=400, detail="room_id required")
            
        result = service.classifier.classify_room(room_id, geometry, topology)
        return {"success": True, "data": result.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/function/{room_type}")
async def get_room_functions(room_type: RoomType):
    """Infers functional semantics for a room type."""
    functions = service.function_inference.infer_functions(room_type)
    return {"success": True, "room_type": room_type, "functions": functions}

@router.get("/activity/{room_type}")
async def get_room_activities(room_type: RoomType):
    """Maps activities to a room type."""
    activities = service.activity_mapper.get_activities(room_type)
    return {"success": True, "room_type": room_type, "activities": activities}

@router.get("/furniture/{room_type}")
async def get_required_furniture(room_type: RoomType):
    """Lists required furniture for a room type."""
    furniture = service.furniture_mapper.get_required_furniture(room_type)
    return {"success": True, "room_type": room_type, "furniture": furniture}

@router.get("/status")
async def get_status():
    """Interior Semantic AI status."""
    return {"status": "Interior Semantic Foundation Active", "version": "1.0.0"}
