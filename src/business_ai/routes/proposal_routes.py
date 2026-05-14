from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from src.business_ai.services.proposal_service import ProposalService

router = APIRouter(prefix="/proposal", tags=["Proposal & Quotation Intelligence"])
service = ProposalService()

@router.post("/generate")
async def generate_proposal(request: Dict[str, Any]):
    """Generates a comprehensive proposal based on lead and BOQ data."""
    try:
        return service.generate_proposal(
            lead_id=request["lead_id"],
            project_id=request["project_id"],
            category=request["category"],
            tier=request["tier"],
            boq_data=request["boq_data"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/quotation/create")
async def create_quotation(boq_data: List[Dict[str, Any]]):
    """Analyzes and creates a quotation summary from raw BOQ data."""
    try:
        return service.analyze_boq_quotation(boq_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/pricing/narrative")
async def get_pricing_narrative(tier: str, complexity: str):
    """Generates an explainable narrative for the pricing structure."""
    try:
        return service.generate_pricing_narrative(tier, complexity)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/milestones/generate")
async def generate_milestones(total_amount: float):
    """Intelligently structures payment milestones for a given total."""
    try:
        return service.generate_milestones(total_amount)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/contracts/summarize")
async def summarize_contract():
    """Generates a summary of standard contract terms and inclusions/exclusions."""
    try:
        return service.summarize_contract_terms()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/version/compare")
async def compare_versions(request: Dict[str, Any]):
    """Compares two proposal versions and highlights key differences."""
    try:
        return service.compare_proposal_versions(request["p1"], request["p2"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/client/adapt")
async def adapt_to_client(request: Dict[str, Any]):
    """Adapts a proposal's tone and focus to match the client tier."""
    try:
        return service.adapt_proposal_to_client(request["proposal_id"], request["tier"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces")
async def get_traces(proposal_id: str):
    """Retrieves explainable AI reasoning traces for a proposal."""
    try:
        return service.get_proposal_traces(proposal_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommendations")
async def get_recommendations(proposal_id: str):
    """Generates strategic recommendations for proposal optimization."""
    try:
        return service.get_recommendations(proposal_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/export/preview")
async def get_export_preview(proposal_id: str):
    """Prepares and returns a preview of the export-ready proposal."""
    try:
        return service.export_preview(proposal_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
