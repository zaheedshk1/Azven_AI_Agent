from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from typing import List, Dict, Any, Optional
from .studio.interior_studio_orchestrator import InteriorStudioOrchestrator
from .ontology.style_types import InteriorStyle
from .models.boq_models import BudgetTier
import asyncio

router = APIRouter(prefix="/interior/studio", tags=["Interior AI Studio"])
orchestrator = InteriorStudioOrchestrator()

# WebSocket management
active_websockets: Dict[str, List[WebSocket]] = {}

@router.websocket("/ws/{session_id}")
async def interior_studio_websocket(websocket: WebSocket, session_id: str):
    await websocket.accept()
    if session_id not in active_websockets:
        active_websockets[session_id] = []
    active_websockets[session_id].append(websocket)
    try:
        while True:
            # Stay open and wait for messages if needed
            await websocket.receive_text()
    except WebSocketDisconnect:
        active_websockets[session_id].remove(websocket)
    except Exception:
        if session_id in active_websockets:
            active_websockets[session_id].remove(websocket)

async def broadcast_update(session_id: str, payload: Dict[str, Any]):
    if session_id in active_websockets:
        disconnected = []
        for ws in active_websockets[session_id]:
            try:
                await ws.send_json(payload)
            except Exception:
                disconnected.append(ws)
        for ws in disconnected:
            active_websockets[session_id].remove(ws)

@router.post("/session/start")
async def start_session(project_id: str):
    """Starts a new Interior AI Studio session."""
    try:
        session = orchestrator.start_session(project_id)
        return {"success": True, "data": session.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/analyze")
async def analyze_state(session_id: str, elements: List[Dict[str, Any]], rooms: List[Dict[str, Any]]):
    """Performs a full autonomous analysis of the interior state."""
    try:
        analysis = orchestrator.analyze_studio_state(session_id, elements, rooms)
        # Broadcast the update to connected websockets
        asyncio.create_task(broadcast_update(session_id, {"type": "ANALYSIS_UPDATE", "data": analysis}))
        return {"success": True, "data": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/targets")
async def update_targets(session_id: str, style: Optional[InteriorStyle] = None, budget: Optional[BudgetTier] = None):
    """Updates target style and budget for the session."""
    try:
        orchestrator.update_session_targets(session_id, style, budget)
        return {"success": True, "message": "Targets updated"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces/{session_id}")
async def get_traces(session_id: str):
    """Retrieves operation traces for the session."""
    try:
        traces = orchestrator.get_session_traces(session_id)
        return {"success": True, "data": [t.model_dump() for t in traces]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_status():
    """Interior AI Studio system status."""
    return {
        "status": "Interior AI Studio Active",
        "active_sessions": len(orchestrator.sessions.list_active_sessions()),
        "version": "1.0.0"
    }
