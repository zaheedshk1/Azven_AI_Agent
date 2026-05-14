from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.business_ai.services.marketing_service import MarketingService
from src.business_ai.models.business_models import (
    MarketingChannel, ProjectCategory, ClientTier
)

router = APIRouter(prefix="/marketing", tags=["marketing-campaign-intelligence"])
service = MarketingService()

@router.post("/campaign/generate")
async def generate_campaign(data: Dict[str, Any] = Body(...)):
    """Generates a comprehensive marketing campaign."""
    try:
        return service.generate_campaign(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/caption/generate")
async def generate_caption(tone: str, hook_type: str = "DEFAULT"):
    """Generates intelligent captions based on tone."""
    try:
        return service.generate_caption(tone, hook_type)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/hashtags/optimize")
async def optimize_hashtags(platform: MarketingChannel, category: ProjectCategory):
    """Optimizes hashtags for engagement and relevance."""
    try:
        return service.optimize_hashtags(platform, category)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/audience/analyze")
async def analyze_audience(tier: ClientTier):
    """Analyzes and recommends audience segments."""
    try:
        return service.analyze_audience(tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/platform/adapt")
async def adapt_content(post_data: Dict[str, Any], target_platform: MarketingChannel):
    """Adapts content variants across multiple platforms."""
    try:
        return service.adapt_content(post_data, target_platform)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/engagement/forecast")
async def forecast_engagement(campaign_data: Dict[str, Any]):
    """Forecasts campaign engagement and reach."""
    try:
        return service.forecast_engagement(campaign_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/content/schedule")
async def get_schedule(campaign_id: str):
    """Returns optimal posting schedules."""
    try:
        return service.get_schedule(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/campaign/analyze")
async def analyze_campaign(campaign_id: str):
    """Calculates campaign performance metrics and scores."""
    try:
        return service.analyze_campaign(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces")
async def get_traces(campaign_id: str):
    """Returns explainable marketing traces."""
    try:
        return service.get_traces(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommendations")
async def get_recommendations(campaign_id: str):
    """Provides recommendations for campaign optimization."""
    try:
        return service.get_recommendations(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
