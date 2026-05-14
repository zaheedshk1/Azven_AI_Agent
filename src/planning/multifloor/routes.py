from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.planning.multifloor.engine.multifloor_orchestrator import MultiFloorOrchestrator

router = APIRouter(prefix="/multifloor", tags=["multifloor"])
orchestrator = MultiFloorOrchestrator()

@router.post("/analyze")
async def analyze_tower(payload: Dict[str, Any]):
    try:
        return orchestrator.analyze_tower(payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/zoning")
async def check_zoning(payload: Dict[str, Any]):
    # Simplified access to zoning engine
    res = orchestrator.analyze_tower(payload)
    return res["analysis"]["zoning"]

@router.post("/circulation")
async def check_circulation(payload: Dict[str, Any]):
    res = orchestrator.analyze_tower(payload)
    return res["analysis"]["elevators"]

@router.post("/evacuation")
async def check_evacuation(payload: Dict[str, Any]):
    res = orchestrator.analyze_tower(payload)
    return res["analysis"]["evacuation"]

@router.post("/elevators")
async def check_elevators(payload: Dict[str, Any]):
    res = orchestrator.analyze_tower(payload)
    return res["analysis"]["elevators"]

@router.post("/optimize")
async def get_optimizations(payload: Dict[str, Any]):
    res = orchestrator.analyze_tower(payload)
    return {"recommendations": res["score"]["recommendations"]}

@router.get("/score")
async def get_score():
    return {"message": "POST to /multifloor/analyze to get a score for a specific tower."}
