from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.business_ai.services.crm_service import CRMService
from src.business_ai.models.business_models import CRMStage

router = APIRouter(prefix="/crm", tags=["crm-lead-intelligence"])
service = CRMService()

@router.post("/lead/analyze")
async def analyze_lead(data: Dict[str, Any] = Body(...)):
    """Comprehensive analysis of a lead opportunity."""
    try:
        return service.analyze_lead(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/lead/score")
async def score_lead(lead_id: str, budget: float, activity: float = 0.5):
    """Scores a lead based on budget and activity level."""
    try:
        return service.score_lead(lead_id, budget, activity)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/client/qualify")
async def qualify_client(lead_id: str, data: Dict[str, Any] = Body(...)):
    """Qualifies a client based on intent and readiness."""
    try:
        return service.qualify_client(lead_id, data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/followup/generate")
async def generate_followup(lead_id: str, days_inactive: int = 3):
    """Generates automated follow-up recommendations."""
    try:
        return service.generate_followup(lead_id, days_inactive)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/conversation/summarize")
async def summarize_conversation(lead_id: str, transcript: str = Body(...)):
    """Summarizes a client conversation and extracts action items."""
    try:
        return service.summarize_conversation(lead_id, transcript)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sales/predict")
async def predict_sales(lead_id: str, stage: CRMStage):
    """Predicts conversion dates and sales outcomes."""
    try:
        return service.predict_sales(lead_id, stage)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/opportunity/forecast")
async def forecast_opportunity(leads: List[Dict[str, Any]] = Body(...)):
    """Forecasts revenue potential from a group of leads."""
    try:
        return service.forecast_opportunity(leads)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/pipeline/analyze")
async def analyze_pipeline():
    """Analyzes the current CRM pipeline health and bottlenecks."""
    try:
        return service.analyze_pipeline()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces")
async def get_traces(lead_id: str):
    """Returns explainable CRM reasoning traces."""
    try:
        return service.get_traces(lead_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommendations")
async def get_recommendations(lead_id: str):
    """Provides strategic CRM recommendations for a lead."""
    try:
        return service.get_recommendations(lead_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reminders")
async def get_reminders(lead_id: str):
    """Returns intelligent sales reminders."""
    try:
        return service.get_reminders(lead_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/priority/rank")
async def rank_priority(leads: List[Dict[str, Any]] = Body(...)):
    """Ranks a set of leads by priority and strategic value."""
    try:
        return service.rank_priority(leads)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
