from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from src.business_ai.services.presentation_service import PresentationService

router = APIRouter(prefix="/portfolio", tags=["Portfolio & Presentation Intelligence"])
service = PresentationService()

@router.post("/generate")
async def generate_portfolio(request: Dict[str, Any]):
    """Generates a comprehensive project portfolio."""
    try:
        return service.generate_portfolio(
            title=request["title"],
            project_ids=request["project_ids"],
            tier=request["tier"],
            persona=request["persona"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/case-study/create")
async def create_case_study(request: Dict[str, Any]):
    """Generates a detailed project case study."""
    try:
        return service.create_case_study(request["title"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/project/categorize")
async def categorize_project(complexity: str, style: str):
    """Categorizes a project for targeted portfolio inclusion."""
    try:
        return service.categorize_project(complexity, style)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/storytelling/generate")
async def generate_storytelling(project_name: str):
    """Generates a transformation narrative for a project."""
    try:
        return service.generate_storytelling(project_name)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/presentation/build")
async def build_presentation(request: Dict[str, Any]):
    """Builds an automated presentation deck."""
    try:
        return service.build_presentation(request["title"], request["persona"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/slides/optimize")
async def optimize_slides(deck: Dict[str, Any]):
    """Optimizes slide sequencing and visual hierarchy."""
    try:
        return service.optimize_slides(deck)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/persona/adapt")
async def adapt_to_persona(persona: str):
    """Retrieves adaptation profiles for a specific client persona."""
    try:
        return service.adapt_to_persona(persona)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/branding/analyze")
async def analyze_branding(tier: str):
    """Analyzes and recommends branding profiles based on client tier."""
    try:
        return service.analyze_branding(tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces")
async def get_traces(portfolio_id: str):
    """Retrieves explainable AI reasoning traces for portfolio decisions."""
    try:
        return service.get_portfolio_traces(portfolio_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommendations")
async def get_recommendations(tier: str):
    """Generates project recommendations for portfolio inclusion."""
    try:
        return service.get_recommendations(tier)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/export/preview")
async def get_export_preview(portfolio_id: str):
    """Prepares and returns a preview of the export-ready portfolio."""
    try:
        return service.export_preview(portfolio_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
