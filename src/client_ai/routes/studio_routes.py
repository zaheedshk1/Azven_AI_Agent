from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from typing import List, Dict, Any, Optional
import asyncio
import json

router = APIRouter(prefix="/client/studio", tags=["Client AI Studio"])

# WebSocket management
active_websockets: Dict[str, List[WebSocket]] = {}

@router.websocket("/ws/{session_id}")
async def client_studio_websocket(websocket: WebSocket, session_id: str):
    await websocket.accept()
    if session_id not in active_websockets:
        active_websockets[session_id] = []
    active_websockets[session_id].append(websocket)
    try:
        while True:
            # Stay open and wait for messages if needed
            data = await websocket.receive_text()
            # Handle incoming messages if any
    except WebSocketDisconnect:
        active_websockets[session_id].remove(websocket)
    except Exception:
        if session_id in active_websockets:
            active_websockets[session_id].remove(websocket)

async def broadcast_client_update(session_id: str, payload: Dict[str, Any]):
    if session_id in active_websockets:
        disconnected = []
        for ws in active_websockets[session_id]:
            try:
                await ws.send_json(payload)
            except Exception:
                disconnected.append(ws)
        for ws in disconnected:
            active_websockets[session_id].remove(ws)

@router.get("/status")
async def get_status():
    return {
        "status": "Client AI Studio Active",
        "active_sessions": len(active_websockets),
        "version": "1.0.0"
    }

# This function can be called by other services to trigger UI updates
def trigger_ui_update(session_id: str, update_type: str, data: Any):
    asyncio.create_task(broadcast_client_update(session_id, {
        "type": update_type,
        "data": data,
        "timestamp": asyncio.get_event_loop().time()
    }))
