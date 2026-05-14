from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from typing import Dict, Any, List
from src.interior_ai.coordination.interior_multi_agent_orchestrator import interior_multi_agent_orchestrator
from src.interior_ai.coordination.agent_registry import interior_agent_registry
from src.interior_ai.coordination.coordination_session import CoordinationSession
import asyncio

router = APIRouter(prefix="/interior/multi-agent", tags=["Interior Multi-Agent"])

# WebSocket management
active_websockets: Dict[str, List[WebSocket]] = {}

@router.websocket("/ws/{session_id}")
async def multi_agent_websocket(websocket: WebSocket, session_id: str):
    """
    WebSocket endpoint for multi-agent coordination events.
    """
    await websocket.accept()
    if session_id not in active_websockets:
        active_websockets[session_id] = []
    active_websockets[session_id].append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        if session_id in active_websockets:
            active_websockets[session_id].remove(websocket)
    except Exception:
        if session_id in active_websockets:
            active_websockets[session_id].remove(websocket)

async def broadcast_multi_agent_update(session_id: str, payload: Dict[str, Any]):
    """
    Broadcasts multi-agent updates to all connected clients.
    """
    if session_id in active_websockets:
        disconnected = []
        for ws in active_websockets[session_id]:
            try:
                await ws.send_json(payload)
            except Exception:
                disconnected.append(ws)
        for ws in disconnected:
            active_websockets[session_id].remove(ws)

@router.post("/analyze")
async def analyze_design(session_id: str, design_data: Dict[str, Any]):
    """
    Triggers a multi-agent design analysis.
    """
    try:
        result = interior_multi_agent_orchestrator.analyze_design(session_id, design_data)
        
        # Broadcast the update
        asyncio.create_task(broadcast_multi_agent_update(session_id, {
            "type": "MULTI_AGENT_ANALYSIS_UPDATE",
            "data": result
        }))
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """
    Retrieves the state of a coordination session.
    """
    session = interior_multi_agent_orchestrator.session_manager.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.get("/agents")
async def list_agents():
    """
    Lists all registered agents and their capabilities.
    """
    agents = []
    for agent_id in interior_agent_registry.list_agents():
        meta = interior_agent_registry.get_metadata(agent_id)
        agents.append({
            "agent_id": agent_id,
            "metadata": meta.model_dump() if meta else None
        })
    return agents

@router.get("/conflicts/{session_id}")
async def get_conflicts(session_id: str):
    """
    Retrieves detected conflicts for a session.
    """
    # In a real scenario, this might pull from session history
    session = interior_multi_agent_orchestrator.session_manager.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session.conflict_history

@router.get("/consensus/{session_id}")
async def get_consensus(session_id: str, design_data: Dict[str, Any]):
    """
    Calculates design consensus for a given design state.
    """
    # This is simplified; normally it would use the latest session state
    agent_outputs = interior_multi_agent_orchestrator._collect_agent_outputs(design_data)
    consensus = interior_multi_agent_orchestrator.consensus_engine.calculate_consensus(agent_outputs)
    return consensus
