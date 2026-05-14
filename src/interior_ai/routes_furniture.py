from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List
from .services.furniture_intelligence_service import FurnitureIntelligenceService
from .furniture.furniture_catalog import FurnitureCatalog

router = APIRouter(prefix="/interior/furniture", tags=["Interior Furniture AI"])
service = FurnitureIntelligenceService()

@router.post("/analyze")
async def analyze_layout(data: Dict[str, Any]):
    """Analyzes a furniture layout for collisions, clearance, and circulation."""
    try:
        session_id = data.get("session_id", "DEFAULT")
        items = data.get("items", [])
        room_geometry = data.get("room_geometry", {})
        
        result = service.analyze_layout(session_id, items, room_geometry)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/validate")
async def validate_layout(data: Dict[str, Any]):
    """Specific endpoint for collision and clearance validation."""
    try:
        session_id = data.get("session_id", "DEFAULT")
        items_data = data.get("items", [])
        room_geometry = data.get("room_geometry", {})
        
        items = service._parse_items(items_data)
        room_poly = service._parse_room_geometry(room_geometry)
        
        validation = service.validator.validate_layout(session_id, items, room_poly)
        return {"success": True, "data": validation.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize")
async def optimize_layout(data: Dict[str, Any]):
    """Suggests optimized furniture placements."""
    try:
        items_data = data.get("items", [])
        room_geometry = data.get("room_geometry", {})
        
        items = service._parse_items(items_data)
        room_poly = service._parse_room_geometry(room_geometry)
        
        suggestions = service.optimizer.suggest_improvements(items, room_poly)
        return {"success": True, "data": [s.model_dump() for s in suggestions]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/catalog")
async def get_catalog():
    """Returns the symbolic furniture catalog."""
    return {"success": True, "catalog": FurnitureCatalog.get_catalog()}

@router.get("/status")
async def get_status():
    """Furniture Intelligence AI status."""
    return {"status": "Furniture Intelligence Engine Active", "version": "1.0.0"}
