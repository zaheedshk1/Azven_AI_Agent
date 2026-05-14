from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from src.client_ai.services.client_semantic_service import client_semantic_service

router = APIRouter(prefix="/client/semantic", tags=["Client Semantic Foundation"])

@router.post("/analyze")
async def analyze_client(data: Dict[str, Any]):
    """
    Performs full semantic analysis of client requirements.
    """
    try:
        result = client_semantic_service.analyze_client(data)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/profile")
async def get_profile(data: Dict[str, Any]):
    """
    Extracts only the client profile from input data.
    """
    try:
        profile = client_semantic_service.classifier.classify(data)
        return profile
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/activity")
async def map_activities(data: Dict[str, Any]):
    """
    Maps input data to symbolic activities.
    """
    try:
        profile = client_semantic_service.classifier.classify(data)
        routines = data.get("routines", [])
        activities = client_semantic_service.activity_engine.map_activities(profile, routines)
        return activities
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/ontology")
async def get_ontology():
    """
    Returns the client profile ontology.
    """
    from src.client_ai.ontology.client_profile_ontology import ClientOntology
    return {
        "profiles": {str(k): v for k, v in ClientOntology.PROFILES.items()},
        "lifestyle_patterns": {str(k): v for k, v in ClientOntology.LIFESTYLE_PATTERNS.items()}
    }
