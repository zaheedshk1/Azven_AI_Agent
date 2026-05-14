from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from src.client_ai.memory.services.client_memory_service import client_memory_service
from src.client_ai.memory.models.memory_models import PreferenceSnapshot, ProjectHistory

router = APIRouter(prefix="/client/memory", tags=["Client Preference Memory"])

@router.get("/profile/{client_id}")
async def get_memory_profile(client_id: str):
    try:
        return client_memory_service.get_profile(client_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/preference/{client_id}")
async def record_preference(client_id: str, snapshot: PreferenceSnapshot):
    try:
        return client_memory_service.record_preference(client_id, snapshot)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/history/{client_id}")
async def add_project_history(client_id: str, record: ProjectHistory):
    try:
        client_memory_service.add_project_to_history(client_id, record)
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/insights/{client_id}")
async def get_memory_insights(client_id: str):
    try:
        return client_memory_service.get_insights(client_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
