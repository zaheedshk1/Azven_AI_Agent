from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect, Body
from typing import List, Dict, Any, Optional
import asyncio
from src.builder_ai.services.builder_semantic_service import BuilderSemanticService
from src.builder_ai.models.builder_models import (
    SiteEvent, SiteActivity, LaborCrew, LiveSiteStatus, RealTimeAlert
)

router = APIRouter(prefix="/builder/live", tags=["builder-realtime"])
service = BuilderSemanticService()

# WebSocket management inherited from service or local
active_websockets: Dict[str, List[WebSocket]] = {}

@router.websocket("/ws/{session_id}")
async def builder_realtime_websocket(websocket: WebSocket, session_id: str):
    await websocket.accept()
    if session_id not in active_websockets:
        active_websockets[session_id] = []
    active_websockets[session_id].append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        active_websockets[session_id].remove(websocket)
    except Exception:
        if session_id in active_websockets:
            active_websockets[session_id].remove(websocket)

async def broadcast_builder_update(session_id: str, payload: Dict[str, Any]):
    if session_id in active_websockets:
        disconnected = []
        for ws in active_websockets[session_id]:
            try:
                await ws.send_json(payload)
            except Exception:
                disconnected.append(ws)
        for ws in disconnected:
            active_websockets[session_id].remove(ws)

def trigger_builder_ui_update(session_id: str, update_type: str, data: Any):
    asyncio.create_task(broadcast_builder_update(session_id, {
        "type": update_type,
        "data": data,
        "timestamp": asyncio.get_event_loop().time()
    }))

@router.post("/site/update")
async def update_site_live(
    event: SiteEvent, 
    activities: List[SiteActivity], 
    crews: List[LaborCrew],
    session_id: str = "default"
):
    """Processes a live site event and broadcasts updates."""
    try:
        result = service.handle_live_event(event, activities, crews)
        trigger_builder_ui_update(session_id, "SITE_EVENT", result)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/site/status")
async def get_live_status(activities: List[SiteActivity], crews: List[LaborCrew]):
    """Returns a real-time status snapshot."""
    try:
        return service.get_live_site_status(activities, crews)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/health/analyze")
async def analyze_health_live(events: List[SiteEvent]):
    """Analyzes site health based on live event stream."""
    try:
        return {"health_status": service.analyze_realtime_health(events)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/events/sync")
async def sync_events(event: SiteEvent):
    """Synchronizes an event across execution sub-systems."""
    try:
        return service.event_sync_engine.synchronize_event(event)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
