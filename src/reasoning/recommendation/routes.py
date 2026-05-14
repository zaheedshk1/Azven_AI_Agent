from fastapi import APIRouter, HTTPException, Body, Path
from typing import List, Dict, Any, Optional
from src.reasoning.recommendation.engine.recommendation_engine import RecommendationIntelligenceEngine
from src.reasoning.recommendation.storage.recommendation_store import RecommendationStore

router = APIRouter(prefix="/recommendation", tags=["Recommendation Intelligence"])
engine = RecommendationIntelligenceEngine()
store = RecommendationStore()

@router.post("/generate")
async def generate_recommendations(
    project_id: str = Body(...),
    context: Dict[str, Any] = Body(...),
    validation_results: List[Dict[str, Any]] = Body(...)
):
    """
    Generates intelligent architectural recommendations and fixes.
    """
    try:
        model = engine.generate_recommendations(project_id, context, validation_results)
        store.add_entry(model)
        return {"status": "success", "data": model.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize")
async def suggest_optimizations(
    context: Dict[str, Any] = Body(...)
):
    """
    Specifically generates architectural optimization suggestions.
    """
    try:
        opts = engine.opt_eng.suggest_optimizations(context)
        return {"status": "success", "optimizations": opts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history/{project_id}")
async def get_recommendation_history(project_id: str = Path(...)):
    """
    Retrieves historical recommendations for a project.
    """
    history = store.get_by_project(project_id)
    return {"status": "success", "history": [h.model_dump() for h in history]}

@router.post("/rank")
async def rank_items(
    recommendations: List[Dict[str, Any]] = Body(...)
):
    """
    Ranks a provided list of recommendation items.
    """
    try:
        ranked = engine.rank_eng.rank_recommendations(recommendations)
        return {"status": "success", "ranked": ranked}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/confidence/{rec_id}")
async def get_confidence_info(rec_id: str = Path(...)):
    """
    Mock confidence check for a specific ID (simulated).
    """
    return {
        "recommendation_id": rec_id,
        "confidence_score": 0.93,
        "safety_priority": "HIGH",
        "historical_success_rate": 0.88
    }
