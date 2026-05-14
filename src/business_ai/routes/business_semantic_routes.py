from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.business_ai.services.business_semantic_service import BusinessSemanticService
from src.business_ai.models.business_models import (
    LeadStatus, LeadPriority, ClientTier, ProjectCategory,
    MarketingChannel, CampaignType, CRMStage
)

router = APIRouter(prefix="/business/semantic", tags=["business-semantic-foundation"])
service = BusinessSemanticService()

@router.post("/analyze")
async def analyze_context(data: Dict[str, Any] = Body(...)):
    """Comprehensive business context analysis."""
    try:
        return service.analyze_business_context(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/lead/classify")
async def classify_lead(data: Dict[str, Any] = Body(...)):
    """Classifies a lead based on budget and engagement."""
    try:
        return service.classify_lead(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/persona/analyze")
async def analyze_persona(lead_data: Dict[str, Any] = Body(...)):
    """Builds a semantic client persona from lead data."""
    try:
        return service.analyze_persona(lead_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/crm/stage")
async def analyze_crm_stage(stage: CRMStage):
    """Analyzes CRM lifecycle stage focus and priority."""
    try:
        return service.analyze_crm_stage(stage)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/campaign/classify")
async def classify_campaign(data: Dict[str, Any] = Body(...)):
    """Classifies a marketing campaign profile."""
    try:
        return service.classify_campaign(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/proposal/semantic")
async def analyze_proposal(category: ProjectCategory, tier: ClientTier):
    """Generates a semantic profile for a project proposal."""
    try:
        return service.analyze_proposal(category, tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/brand/analyze")
async def analyze_brand(tier: ClientTier):
    """Analyzes brand positioning and voice for a target tier."""
    try:
        return service.analyze_brand(tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/ontology")
async def get_ontology():
    """Returns the core marketing and business ontology."""
    try:
        return service.get_ontology()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces")
async def get_traces(lead_id: str):
    """Returns explainable business traces for a lead."""
    try:
        return service.get_traces(lead_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
