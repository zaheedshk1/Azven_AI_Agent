from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from src.business_ai.services.communication_service import CommunicationService

router = APIRouter(prefix="/business/communication", tags=["Business Communication AI"])
service = CommunicationService()

@router.post("/process-cycle")
async def process_communication_cycle(lead_data: Dict[str, Any], context: Dict[str, Any]):
    try:
        return service.process_cycle(lead_data, context)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-email")
async def generate_email(lead_data: Dict[str, Any], intent: str, tone: str):
    try:
        return service.generate_email(lead_data, intent, tone)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/draft-whatsapp")
async def draft_whatsapp(lead_data: Dict[str, Any], text: str, tone: str):
    try:
        return service.draft_whatsapp(lead_data, text, tone)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/summarize-meeting")
async def summarize_meeting(meeting_id: str, transcript: str):
    try:
        return service.summarize_meeting(meeting_id, transcript)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/schedule-follow-up")
async def schedule_follow_up(lead_data: Dict[str, Any]):
    try:
        return service.schedule_follow_up(lead_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/translate")
async def translate_message(text: str, target_langs: List[str]):
    try:
        return service.translate_message(text, target_langs)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/escalation/{sentiment}/{delay_days}")
async def detect_escalation(sentiment: float, delay_days: int):
    try:
        return service.detect_escalation(sentiment, delay_days)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces/{lead_id}")
async def get_communication_traces(lead_id: str):
    try:
        return service.get_communication_traces(lead_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/proposal-share")
async def prepare_proposal_share(proposal_data: Dict[str, Any], channel: str):
    try:
        return service.prepare_proposal_share(proposal_data, channel)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
