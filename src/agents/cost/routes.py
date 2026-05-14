from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .agent import CostAgent

router = APIRouter(prefix="/cost", tags=["Cost Intelligence"])
cost_agent = CostAgent()

@router.post("/analyze")
async def analyze_cost(data: Dict[str, Any]):
    """Full architectural cost intelligence analysis."""
    try:
        return cost_agent.execute({"action": "analyze", "data": data})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/boq")
async def generate_boq(data: Dict[str, Any]):
    """BOQ generation logic."""
    return cost_agent.execute({"action": "boq", "data": data})

@router.post("/estimate")
async def estimate_cost(data: Dict[str, Any]):
    """Cost estimation analysis."""
    return cost_agent.execute({"action": "estimate", "data": data})

@router.post("/materials")
async def analyze_materials(data: Dict[str, Any]):
    """Material intelligence reasoning."""
    return cost_agent.execute({"action": "materials", "data": data})

@router.post("/optimize")
async def optimize_cost(data: Dict[str, Any]):
    """Cost optimization recommendations."""
    return cost_agent.execute({"action": "optimize", "data": data})

@router.get("/status")
async def get_cost_status():
    """Cost system status."""
    return {"status": "Cost Agent Active", "domain": "cost", "version": "1.0.0"}
