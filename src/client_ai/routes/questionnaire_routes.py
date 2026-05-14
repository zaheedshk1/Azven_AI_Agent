from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.models.questionnaire_models import Answer, OnboardingStartRequest, AnswerRequest

router = APIRouter(prefix="/client/questionnaire", tags=["Smart Questionnaire Engine"])

@router.post("/start")
async def start_onboarding(request: OnboardingStartRequest):
    """Starts a new intelligent onboarding session."""
    try:
        client_id = request.client_id or request.session_id or "default_client"
        return questionnaire_service.start_onboarding(client_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/answer")
async def submit_answer(request: AnswerRequest):
    """Submits an answer and retrieves the next adaptive question."""
    try:
        answer_obj = Answer(question_id=request.question_id, value=request.answer)
        return questionnaire_service.submit_answer(request.session_id, answer_obj)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/state/{session_id}")
async def get_state(session_id: str):
    """Retrieves the current state of an onboarding session."""
    state = questionnaire_service.session_manager.get_state(session_id)
    if not state:
        raise HTTPException(status_code=404, detail="Session not found")
    return state

@router.get("/summary/{session_id}")
async def get_summary(session_id: str):
    """Retrieves a summary of requirements and priorities after onboarding."""
    try:
        return questionnaire_service.get_summary(session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
