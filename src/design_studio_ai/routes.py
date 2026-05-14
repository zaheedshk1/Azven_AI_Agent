from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from typing import Any, Dict, List
from .orchestrator.studio_orchestrator import DesignStudioAIOrchestrator

router = APIRouter(prefix="/studio", tags=["Design Studio AI"])
orchestrator = DesignStudioAIOrchestrator()

@router.websocket("/ws/{session_id}")
async def studio_websocket(websocket: WebSocket, session_id: str):
    """WebSocket endpoint for live studio updates."""
    await orchestrator.connect_websocket(session_id, websocket)
    try:
        while True:
            # Wait for any message from client or just stay open
            # This is necessary to keep the websocket alive
            await websocket.receive_text()
    except WebSocketDisconnect:
        orchestrator.disconnect_websocket(session_id, websocket)
    except Exception:
        orchestrator.disconnect_websocket(session_id, websocket)

@router.post("/session/start")
async def start_session(data: Dict[str, Any]):
    """Starts a new Design Studio AI session."""
    try:
        project_id = data.get("project_id", "DEFAULT_PROJ")
        user_id = data.get("user_id", "DEFAULT_USER")
        session = orchestrator.start_studio_session(project_id, user_id)
        return {"success": True, "data": session.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/event")
async def post_event(data: Dict[str, Any]):
    """Captures and processes a design event."""
    try:
        event = orchestrator.process_event(data)
        return {"success": True, "data": event.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sync")
async def sync_state(data: Dict[str, Any]):
    """Synchronizes full symbolic state."""
    try:
        session_id = data.get("session_id")
        geometry = data.get("geometry", {})
        if not session_id:
            raise HTTPException(status_code=400, detail="session_id required")
        
        state = orchestrator.sync_full_state(session_id, geometry)
        return {"success": True, "data": state.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """Retrieves full session info, state, and traces."""
    info = orchestrator.get_session_info(session_id)
    if not info:
        raise HTTPException(status_code=404, detail="Session not found")
    return {"success": True, "data": info}

@router.post("/trace")
async def get_traces(data: Dict[str, Any]):
    """Retrieves operation traces for a session."""
    session_id = data.get("session_id")
    if not session_id:
        raise HTTPException(status_code=400, detail="session_id required")
    
    traces = orchestrator.trace_engine.get_session_traces(session_id)
    return {"success": True, "data": [t.model_dump() for t in traces]}

from .sync.sync_models import SyncUpdate, SyncUpdateType

@router.post("/sync/update")
async def sync_update(data: Dict[str, Any]):
    """Processes an incremental or full synchronization update."""
    try:
        update = SyncUpdate(**data)
        result = orchestrator.sync_engine.process_sync_update(update)
        return {"success": result["success"], "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sync/batch")
async def sync_batch(data: List[Dict[str, Any]]):
    """Processes a batch of synchronization updates."""
    results = []
    for update_data in data:
        try:
            update = SyncUpdate(**update_data)
            results.append(orchestrator.sync_engine.process_sync_update(update))
        except Exception as e:
            results.append({"success": False, "error": str(e)})
    return {"success": True, "results": results}

@router.get("/sync/state/{session_id}")
async def get_sync_state(session_id: str):
    """Retrieves the current symbolic state for a session."""
    state = orchestrator.sync_engine.get_state(session_id)
    if not state:
        raise HTTPException(status_code=404, detail="Session state not found")
    return {"success": True, "data": state.model_dump()}

@router.get("/sync/version/{session_id}")
async def get_sync_version(session_id: str):
    """Retrieves the current version of the session state."""
    version = orchestrator.sync_engine.version_manager.get_current_version(session_id)
    return {"success": True, "version": version}

@router.post("/sync/rebuild")
async def sync_rebuild(data: Dict[str, Any]):
    """Triggers a full rebuild of the symbolic state from current geometry."""
    session_id = data.get("session_id")
    if not session_id:
        raise HTTPException(status_code=400, detail="session_id required")
    
    current_geo = orchestrator.sync_engine.updater.get_geometry(session_id)
    update = SyncUpdate(
        session_id=session_id,
        version=orchestrator.sync_engine.version_manager.get_current_version(session_id),
        update_type=SyncUpdateType.FULL,
        full_geometry=current_geo
    )
    result = orchestrator.sync_engine.process_sync_update(update)
    return {"success": True, "data": result}

@router.get("/sync/status/{session_id}")
async def get_sync_status(session_id: str):
    """Retrieves synchronization status for a session."""
    status = orchestrator.sync_engine.get_session_status(session_id)
    return {"success": True, "data": status.model_dump()}

@router.get("/status")
async def get_status():
    """Design Studio AI system status."""
    return {
        "status": "Design Studio AI Bridge Active",
        "active_sessions": len(orchestrator.session_manager.list_active_sessions()),
        "version": "1.0.0"
    }
