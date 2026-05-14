from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List, Optional
from .recommendation_orchestrator import RecommendationOrchestrator

router = APIRouter(prefix="/recommendations", tags=["Architectural Recommendations"])
orchestrator = RecommendationOrchestrator()

@router.post("/analyze")
async def analyze_design(data: Dict[str, Any]):
    """Runs a full architectural analysis and returns ranked recommendations."""
    session_id = data.get("session_id")
    geometry = data.get("geometry", {})
    topology = data.get("topology", [])
    compliance = data.get("compliance_report")
    
    if not session_id:
        raise HTTPException(status_code=400, detail="session_id required")
    
    report = orchestrator.analyze_design(session_id, geometry, topology, compliance)
    return {"success": True, "data": report.model_dump()}

@router.get("/status")
async def get_status():
    """Recommendation engine status."""
    return {"status": "Active", "version": "1.0.0"}

@router.post("/layout")
async def get_layout_recommendations(data: Dict[str, Any]):
    session_id = data.get("session_id")
    rooms = data.get("rooms", [])
    recs = orchestrator.layout_opt.suggest_improvements(session_id, rooms)
    return {"success": True, "recommendations": [r.model_dump() for r in recs]}

@router.post("/circulation")
async def get_circulation_recommendations(data: Dict[str, Any]):
    session_id = data.get("session_id")
    topology = data.get("topology", [])
    recs = orchestrator.circulation_adv.suggest_improvements(session_id, topology)
    return {"success": True, "recommendations": [r.model_dump() for r in recs]}
