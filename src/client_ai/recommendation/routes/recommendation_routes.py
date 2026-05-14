from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from ..services.recommendation_service import ClientRecommendationOrchestrator
from ..models.recommendation_models import RecommendationBundle

router = APIRouter(prefix="/client/recommendation", tags=["Client Recommendations"])
orchestrator = ClientRecommendationOrchestrator()

@router.post("/generate", response_model=RecommendationBundle)
async def generate_recommendations(payload: Dict[str, Any]):
    """
    Generates a unified bundle of lifestyle, spatial, and financial recommendations.
    """
    try:
        client_data = payload.get("client_data", {})
        spatial_data = payload.get("spatial_data", {})
        return orchestrator.generate_bundle(client_data, spatial_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/conflicts")
async def get_recommendation_conflicts(payload: Dict[str, Any]):
    try:
        client_data = payload.get("client_data", {})
        spatial_data = payload.get("spatial_data", {})
        bundle = orchestrator.generate_bundle(client_data, spatial_data)
        return bundle.conflicts
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/summary")
async def get_recommendation_summary(payload: Dict[str, Any]):
    try:
        client_data = payload.get("client_data", {})
        spatial_data = payload.get("spatial_data", {})
        bundle = orchestrator.generate_bundle(client_data, spatial_data)
        return {
            "client_id": bundle.client_id,
            "count": len(bundle.recommendations),
            "top_priority": [r.title for r in bundle.recommendations if r.priority == "HIGH"],
            "summary": bundle.summary
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
