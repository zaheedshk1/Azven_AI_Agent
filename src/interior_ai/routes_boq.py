from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from .services.boq_intelligence_service import BOQIntelligenceService
from .models.boq_models import ProjectBOQ, BudgetTier

router = APIRouter(prefix="/interior/boq", tags=["Interior BOQ Intelligence"])
service = BOQIntelligenceService()

@router.post("/generate", response_model=ProjectBOQ)
async def generate_boq(project_id: str, rooms_data: List[Dict[str, Any]], budget_tier: BudgetTier):
    """
    Generates a full project BOQ based on room data and budget tier.
    """
    try:
        return service.generate_boq(project_id, rooms_data, budget_tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/furniture")
async def get_furniture_boq(item_type: str, dimensions: Dict[str, float]):
    """
    Returns quantity estimation for a specific furniture item.
    """
    try:
        return service.get_furniture_boq(item_type, dimensions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/ceiling")
async def get_ceiling_boq(area: float, perimeter: float):
    """
    Returns quantity estimation for false ceiling.
    """
    try:
        return service.get_ceiling_boq(area, perimeter)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/paint")
async def get_paint_boq(area: float):
    """
    Returns quantity estimation for painting.
    """
    try:
        return service.get_paint_boq(area)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/lighting")
async def get_lighting_boq(area: float, perimeter: float):
    """
    Returns quantity estimation for lighting fixtures.
    """
    try:
        return service.get_lighting_boq(area, perimeter)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/full", response_model=ProjectBOQ)
async def get_full_boq(project_id: str, rooms_data: List[Dict[str, Any]], budget_tier: BudgetTier):
    """
    Generates a full project BOQ (alias for /generate).
    """
    return await generate_boq(project_id, rooms_data, budget_tier)

@router.post("/optimize")
async def optimize_boq(budget_tier: BudgetTier):
    """
    Provides cost optimization suggestions for a given budget tier.
    """
    try:
        return service.get_optimizations(budget_tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/package")
async def get_package(room_type: str, budget_tier: BudgetTier):
    """
    Generates modular package suggestions for a specific room type and budget.
    """
    try:
        return service.get_package(room_type, budget_tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/materials")
async def get_material_takeoff(room_id: str, area: float, perimeter: float):
    """
    Returns material takeoff quantities for a given room dimension.
    """
    try:
        return service.get_material_takeoff(room_id, area, perimeter)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_boq_status():
    """
    Returns the status of the Interior BOQ Intelligence Engine.
    """
    return {
        "status": "ACTIVE",
        "engine": "Interior BOQ & Cost Intelligence Engine",
        "version": "1.1.0",
        "supported_tiers": [t.value for t in BudgetTier]
    }
