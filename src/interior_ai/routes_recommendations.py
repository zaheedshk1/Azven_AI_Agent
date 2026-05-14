from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from .recommendations.recommendation_orchestrator import InteriorRecommendationOrchestrator
from .models.recommendation_models import RecommendationReport
from .models.interior_models import InteriorRoomState
from .models.boq_models import BudgetTier

router = APIRouter(prefix="/interior/recommend", tags=["Interior Recommendation Engine"])
orchestrator = InteriorRecommendationOrchestrator()

@router.post("/analyze", response_model=RecommendationReport)
async def analyze_design(room_state: InteriorRoomState, budget_tier: BudgetTier):
    """
    Analyzes an interior design and provides full recommendations and scoring.
    """
    try:
        return orchestrator.generate_full_report(room_state, budget_tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/luxury")
async def get_luxury_recommendations(room_state: InteriorRoomState, budget_tier: BudgetTier):
    """
    Returns recommendations specifically for luxury and aesthetic enhancement.
    """
    try:
        return orchestrator.luxury_advisor.generate_recommendations(room_state, budget_tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/space")
async def get_space_recommendations(room_state: InteriorRoomState):
    """
    Returns recommendations for spatial optimization and circulation.
    """
    try:
        recs = []
        recs.extend(orchestrator.circulation_advisor.generate_recommendations(room_state))
        recs.extend(orchestrator.space_engine.analyze_space(room_state))
        return recs
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/mood")
async def get_mood_recommendations(room_state: InteriorRoomState):
    """
    Returns recommendations for mood, ambience, and lighting scenes.
    """
    try:
        return orchestrator.mood_advisor.generate_recommendations(room_state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/budget")
async def get_budget_recommendations(room_state: InteriorRoomState, budget_tier: BudgetTier):
    """
    Returns budget-aware material and execution alternatives.
    """
    try:
        return orchestrator.budget_advisor.generate_recommendations(room_state, budget_tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/full")
async def get_full_recommendations(room_state: InteriorRoomState, budget_tier: BudgetTier):
    """
    Alias for /analyze. Returns the full recommendation report.
    """
    return await analyze_design(room_state, budget_tier)

@router.get("/status")
async def get_recommendation_status():
    """
    Returns the status of the Interior Recommendation Engine.
    """
    return {
        "status": "ACTIVE",
        "engine": "Interior Recommendation & Design Scoring Engine",
        "version": "1.0.0",
        "advisors": ["Luxury", "Circulation", "Mood", "Budget", "Style", "Space"]
    }
