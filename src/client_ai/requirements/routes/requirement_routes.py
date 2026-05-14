from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from src.client_ai.requirements.services.requirement_service import requirement_service

router = APIRouter(prefix="/client/requirements", tags=["Requirement Intelligence Engine"])

@router.post("/analyze")
async def analyze_requirements(data: Dict[str, Any]):
    """
    Performs full conversion of human intent into architectural requirements.
    """
    try:
        return requirement_service.analyze_requirements(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/intent")
async def classify_intent(data: Dict[str, Any]):
    """
    Only classifies design intent from client data.
    """
    try:
        profile = data.get("profile", {})
        onboarding = data.get("onboarding", {})
        return requirement_service.intent_classifier.classify_intent(profile, onboarding)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/emotional")
async def map_emotion(statement: str):
    """
    Maps an emotional statement to design parameters.
    """
    try:
        return requirement_service.emotional_mapper.map_emotion(statement)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
