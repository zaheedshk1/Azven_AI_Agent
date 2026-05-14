from fastapi import APIRouter, HTTPException, WebSocket, WebSocketDisconnect
from typing import List, Dict, Any, Optional
from src.business_ai.services.realtime_business_service import RealTimeBusinessService
from src.business_ai.services.business_ws_manager import business_ws_manager

router = APIRouter(prefix="/business/realtime", tags=["Business Real-Time AI"])
service = RealTimeBusinessService()

@router.websocket("/ws/{session_id}")
async def business_realtime_websocket(websocket: WebSocket, session_id: str):
    await business_ws_manager.connect(websocket)
    try:
        while True:
            # Keep connection alive, though we mostly broadcast
            data = await websocket.receive_text()
            # Handle incoming messages if needed
    except WebSocketDisconnect:
        business_ws_manager.disconnect(websocket)

@router.post("/process-event")
async def process_live_event(event_type: str, payload: Dict[str, Any]):
    try:
        return await service.process_event(event_type, payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/dashboard")
async def get_live_dashboard():
    try:
        return service.get_live_dashboard()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/conversion/monitor")
async def monitor_conversions(conversions: int, total: int):
    try:
        return service.monitor_conversions(conversions, total)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/health/propagate")
async def propagate_health(scores: Dict[str, float]):
    try:
        return service.propagate_health(scores)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/revenue/monitor")
async def monitor_revenue(actual: float, projected: float):
    try:
        return service.monitor_revenue(actual, projected)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/executive-alert")
async def generate_executive_alert(title: str, severity: str, action: str):
    try:
        return service.generate_executive_alert(title, severity, action)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/anomalies/{source}/{value}/{threshold}")
async def detect_anomaly(source: str, value: float, threshold: float):
    try:
        return service.detect_anomaly(source, value, threshold)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
