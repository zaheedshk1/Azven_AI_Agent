from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.reasoning.context.engine.context_engine import ContextEngine

router = APIRouter(prefix="/context", tags=["Contextual Reasoning"])
engine = ContextEngine()

@router.post("/analyze")
async def analyze_context(
    input_data: Dict[str, Any] = Body(..., example={"building_type": "hospital", "occupancy": 300, "jurisdiction": "NBC"})
):
    """
    Analyzes architectural context and risk profile.
    """
    try:
        result = engine.analyze_context(input_data)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/tradeoffs")
async def evaluate_tradeoffs(
    proposed_changes: Dict[str, Any] = Body(..., example={"corridor_width": 1500, "fire_doors": True})
):
    """
    Evaluates tradeoffs between safety, cost, and spatial efficiency.
    """
    try:
        result = engine.tradeoff_engine.evaluate_tradeoffs(proposed_changes)
        return {"status": "success", "tradeoffs": result.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/classify")
async def classify_building(
    building_type: str = Body(..., example="mall"),
    metadata: Dict[str, Any] = Body({})
):
    """
    Classifies building type into risk and priority categories.
    """
    try:
        result = engine.classifier.classify(building_type, metadata)
        return {"status": "success", "classification": result.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
