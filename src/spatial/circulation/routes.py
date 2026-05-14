from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.circulation_orchestrator import CirculationOrchestrator

router = APIRouter(prefix="/circulation", tags=["Circulation Intelligence"])
orchestrator = CirculationOrchestrator()

@router.post("/analyze")
async def analyze_circulation(data: Dict[str, Any]):
    """Full circulation and movement intelligence analysis."""
    try:
        return orchestrator.analyze_circulation(data).dict()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/accessibility")
async def analyze_accessibility(data: Dict[str, Any]):
    """Targeted accessibility analysis."""
    path = data.get("path", [])
    node_data = data.get("node_data", {})
    return orchestrator.accessibility.analyze_accessibility(path, node_data).dict()

@router.post("/evacuation")
async def analyze_evacuation(data: Dict[str, Any]):
    """Targeted evacuation continuity analysis."""
    graph = data.get("graph", {})
    exit_nodes = data.get("exit_nodes", [])
    travel_distances = data.get("travel_distances", {})
    return orchestrator.evacuation.analyze_evacuation(graph, exit_nodes, travel_distances).dict()

@router.post("/path")
async def find_path(data: Dict[str, Any]):
    """Symbolic pathfinding between nodes."""
    start = data.get("start")
    end = data.get("end")
    graph = data.get("graph", {})
    return orchestrator.pathfinding.find_path(start, end, graph)

@router.get("/status")
async def get_circulation_status():
    """Circulation system status."""
    return {"status": "Circulation Intelligence Active", "domain": "circulation", "version": "1.0.0"}
