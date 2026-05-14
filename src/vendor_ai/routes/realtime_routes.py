from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from typing import List, Dict, Any, Optional
import asyncio
from src.vendor_ai.services.realtime_procurement_service import RealTimeProcurementService

router = APIRouter(prefix="/vendor/realtime", tags=["vendor-realtime"])
service = RealTimeProcurementService()

# WebSocket management
active_websockets: Dict[str, List[WebSocket]] = {}

@router.websocket("/ws/{session_id}")
async def vendor_realtime_websocket(websocket: WebSocket, session_id: str):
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

async def broadcast_vendor_update(session_id: str, payload: Dict[str, Any]):
    if session_id in active_websockets:
        disconnected = []
        for ws in active_websockets[session_id]:
            try:
                await ws.send_json(payload)
            except Exception:
                disconnected.append(ws)
        for ws in disconnected:
            active_websockets[session_id].remove(ws)

def trigger_vendor_ui_update(session_id: str, update_type: str, data: Any):
    asyncio.create_task(broadcast_vendor_update(session_id, {
        "type": update_type,
        "data": data,
        "timestamp": asyncio.get_event_loop().time()
    }))

@router.post("/event")
async def process_event(data: Dict[str, Any]):
    try:
        session_id = data.get("session_id", "default")
        result = service.handle_event(session_id, data)
        trigger_vendor_ui_update(session_id, "PROCUREMENT_EVENT", result)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/inventory")
async def update_inventory(data: Dict[str, Any]):
    try:
        session_id = data.get("session_id", "default")
        result = service.trigger_inventory_update(
            session_id,
            data.get("item_id"),
            data.get("stock_level")
        )
        trigger_vendor_ui_update(session_id, "INVENTORY_UPDATE", result)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/pricing")
async def update_pricing(data: Dict[str, Any]):
    try:
        session_id = data.get("session_id", "default")
        result = service.trigger_pricing_update(
            session_id,
            data.get("item_id"),
            data.get("old_price"),
            data.get("new_price")
        )
        trigger_vendor_ui_update(session_id, "PRICING_UPDATE", result)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
