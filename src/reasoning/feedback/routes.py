from fastapi import APIRouter, HTTPException, Body, Path
from typing import List, Dict, Any, Optional
from src.reasoning.feedback.engine.feedback_engine import FeedbackEngine

router = APIRouter(prefix="/feedback", tags=["Self-Improving Feedback Intelligence"])
engine = FeedbackEngine()

@router.post("/store")
async def record_outcome(
    project_id: str = Body(...),
    issue_type: str = Body(...),
    action: str = Body(...),
    outcome: str = Body(...),
    recommendation_id: Optional[str] = Body(None),
    human_override: bool = Body(False),
    alternative_action: Optional[str] = Body(None)
):
    """
    Records a validation or reasoning outcome for future system improvement.
    """
    try:
        result = engine.record_outcome(
            project_id, issue_type, action, outcome, 
            recommendation_id, human_override, alternative_action
        )
        return {"status": "success", "feedback": result.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history/{project_id}")
async def get_project_history(project_id: str = Path(...)):
    """
    Returns the historical feedback for a specific project.
    """
    history = engine.store.get_by_project(project_id)
    return {"status": "success", "history": [h.model_dump() for h in history]}

@router.get("/recommendations/stats")
async def get_recommendation_stats():
    """
    Returns effectiveness statistics for all recommendations.
    """
    return {"status": "success", "stats": engine.scorer.get_all_stats()}

@router.get("/rules/effectiveness")
async def get_rule_effectiveness():
    """
    Returns metrics on rule effectiveness and override frequencies.
    """
    stats = engine.get_improvement_stats()
    return {"status": "success", "patterns": stats["correction_patterns"]}

@router.post("/optimize")
async def generate_optimizations():
    """
    Identifies and proposes optimizations to reasoning strategies based on outcomes.
    """
    try:
        opts = engine.optimization_engine.generate_optimizations()
        return {"status": "success", "optimizations": [o.model_dump() for o in opts]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
