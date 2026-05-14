from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.reasoning.conflicts.engine.conflict_engine import ConflictEngine

router = APIRouter(prefix="/conflicts", tags=["Conflict Resolution AI"])
engine = ConflictEngine()

@router.post("/analyze")
async def analyze_conflict(
    rule_a: Dict[str, Any] = Body(...),
    rule_b: Dict[str, Any] = Body(...)
):
    """
    Analyzes and resolves a conflict between two rules.
    """
    try:
        result = engine.resolve_rule_conflict(rule_a, rule_b)
        return {"status": "success", "resolution": result.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/resolve")
async def resolve_tradeoff(
    parameter: str = Body(...),
    options: List[float] = Body(...),
    priorities: List[str] = Body(...)
):
    """
    Resolves a spatial tradeoff based on priorities.
    """
    try:
        result = engine.resolve_tradeoff(parameter, options, priorities)
        return {"status": "success", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/arbitrate")
async def arbitrate_priorities(
    priorities: List[str] = Body(...)
):
    """
    Arbitrates between competing priorities to find the winning strategy.
    """
    try:
        result = engine.arbitrate_priorities(priorities)
        return {"status": "success", "arbitration": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_engine_status():
    """
    Returns the status and confidence metrics of the conflict engine.
    """
    return {"status": "success", "metrics": engine.get_resolution_status()}
