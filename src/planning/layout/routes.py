from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.planning.layout.engine.layout_orchestrator import LayoutOrchestrator

router = APIRouter(prefix="/layout", tags=["layout"])
orchestrator = LayoutOrchestrator()

@router.post("/analyze")
async def analyze_layout(payload: Dict[str, Any]):
    return orchestrator.analyze_layout(payload)

@router.post("/efficiency")
async def check_efficiency(payload: Dict[str, Any]):
    from src.planning.layout.models.layout_model import LayoutModel, RoomLayout
    rooms = [RoomLayout(**r) for r in payload.get("rooms", [])]
    layout = LayoutModel(project_id="TEMP", rooms=rooms, circulation_area=payload.get("circulation_area", 0.0))
    return orchestrator.efficiency_engine.analyze_efficiency(layout)

@router.post("/flow")
async def check_flow(payload: Dict[str, Any]):
    from src.planning.layout.models.layout_model import LayoutModel, RoomLayout
    rooms = [RoomLayout(**r) for r in payload.get("rooms", [])]
    layout = LayoutModel(project_id="TEMP", rooms=rooms)
    return orchestrator.flow_engine.analyze_flow(layout)

@router.post("/daylight")
async def check_daylight(payload: Dict[str, Any]):
    from src.planning.layout.models.layout_model import LayoutModel, RoomLayout
    rooms = [RoomLayout(**r) for r in payload.get("rooms", [])]
    layout = LayoutModel(project_id="TEMP", rooms=rooms)
    return orchestrator.daylight_engine.analyze_daylight(layout)

@router.post("/ventilation")
async def check_ventilation(payload: Dict[str, Any]):
    from src.planning.layout.models.layout_model import LayoutModel, RoomLayout
    rooms = [RoomLayout(**r) for r in payload.get("rooms", [])]
    layout = LayoutModel(project_id="TEMP", rooms=rooms)
    return orchestrator.ventilation_engine.analyze_ventilation(layout)

@router.post("/optimize")
async def get_optimizations(payload: Dict[str, Any]):
    # This usually requires full analysis results first
    full_res = orchestrator.analyze_layout(payload)
    return {"optimizations": full_res["optimizations"]}

@router.get("/score")
async def get_layout_score():
    # Placeholder for general scoring logic or history
    return {"message": "POST to /layout/analyze to get a score for a specific layout."}
