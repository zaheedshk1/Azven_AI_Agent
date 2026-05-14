from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from src.client_ai.coordination.orchestrator.coordination_orchestrator import client_coordination_orchestrator
from src.client_ai.coordination.websocket.coordination_socket import coordination_socket_manager

router = APIRouter(prefix="/client/coordination", tags=["Client Multi-Agent Coordination"])

@router.post("/update/{session_id}")
async def coordinate_update(session_id: str, questionnaire_answers: Dict[str, Any]):
    """Triggers a full multi-agent coordination cycle."""
    try:
        result = client_coordination_orchestrator.coordinate_onboarding_update(session_id, questionnaire_answers)
        
        # Notify via WebSocket
        coordination_socket_manager.notify_intent_update(session_id, result["intent"])
        coordination_socket_manager.notify_conflict_resolution(session_id, result["conflicts"])
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/state/{session_id}")
async def get_coordination_state(session_id: str):
    """Retrieves the current coordinated design state."""
    state = client_coordination_orchestrator.get_coordination_state(session_id)
    if not state["intent"]:
        raise HTTPException(status_code=404, detail="No coordination state found for this session.")
    return state

@router.get("/traces/{session_id}")
async def get_coordination_traces(session_id: str):
    """Retrieves all coordination traces for a session."""
    from src.client_ai.coordination.traces.trace_manager import trace_manager
    return trace_manager.get_session_traces(session_id)
