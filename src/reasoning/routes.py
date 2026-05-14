from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.reasoning.engine.reasoning_engine import ReasoningEngine

router = APIRouter(prefix="/reasoning", tags=["Reasoning Engine"])
engine = ReasoningEngine()

@router.post("/analyze")
async def analyze_result(
    input_data: Dict[str, Any] = Body(..., example={"occupancy": 150, "corridor_width": 950}),
    status: str = Body(..., example="FAIL"),
    reason: str = Body(..., example="Corridor width below 1200mm required for high occupancy."),
    rule_id: Optional[str] = Body(None, example="NBC_2016_4.2_CORRIDOR")
):
    """
    Analyzes a validation result to generate step-by-step reasoning, traces, and recommendations.
    """
    try:
        result = engine.analyze_result(input_data, status, reason, rule_id)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/explain")
async def explain_result(
    status: str = Body(...),
    reason: str = Body(...),
    rule_id: Optional[str] = Body(None)
):
    """
    Generates a human-readable explanation for a specific result.
    """
    try:
        # Re-use analyze logic for consistency
        result = engine.analyze_result({}, status, reason, rule_id)
        return {"status": "success", "explanation": result["explanation"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recommend")
async def get_recommendations(
    rule_id: str = Body(...),
    input_data: Dict[str, Any] = Body({})
):
    """
    Provides architectural recommendations based on a rule and input data.
    """
    try:
        result = engine.analyze_result(input_data, "FAIL", "Recommendation request", rule_id)
        return {"status": "success", "recommendations": result["recommendations"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/trace")
async def get_trace(
    input_keys: List[str] = Body(...),
    activated_rules: List[str] = Body(...),
    status: str = Body(...)
):
    """
    Generates a deterministic decision trace.
    """
    try:
        trace = engine.trace_engine.generate_trace(input_keys, activated_rules, status)
        return {"status": "success", "trace": trace.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
