from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List
from .realtime_compliance_engine import RealtimeComplianceEngine
from src.design_studio_ai.sync.sync_models import SyncUpdate
from .trace_generator import ComplianceTraceGenerator
from .recommendation_engine import ComplianceRecommendationEngine

router = APIRouter(prefix="/realtime-compliance", tags=["Real-time Compliance"])
compliance_engine = RealtimeComplianceEngine()
trace_generator = ComplianceTraceGenerator()
rec_engine = ComplianceRecommendationEngine()

@router.post("/validate")
async def validate_full(data: Dict[str, Any]):
    """Runs a full compliance validation on the current design state."""
    session_id = data.get("session_id")
    if not session_id:
        raise HTTPException(status_code=400, detail="session_id required")
    
    # In a real system, we'd fetch current state from the SyncEngine
    report = compliance_engine.generate_report(session_id)
    return {"success": True, "data": report.model_dump()}

@router.post("/incremental")
async def validate_incremental(data: Dict[str, Any]):
    """Processes an incremental geometry update and re-validates affected zones."""
    try:
        update = SyncUpdate(**data.get("update", {}))
        topology = data.get("topology", [])
        geometry = data.get("geometry", {})
        
        result = compliance_engine.process_incremental_update(update, topology, geometry)
        return {"success": True, "data": result.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/project/{session_id}")
async def get_project_compliance(session_id: str):
    """Retrieves the full compliance report for a project session."""
    report = compliance_engine.generate_report(session_id)
    return {"success": True, "data": report.model_dump()}

@router.get("/violations/{session_id}")
async def get_violations(session_id: str):
    """Retrieves all active violations for a session."""
    report = compliance_engine.generate_report(session_id)
    return {"success": True, "violations": [v.model_dump() for v in report.active_violations]}

@router.get("/risk/{session_id}")
async def get_risk_score(session_id: str):
    """Retrieves the overall risk score for a project."""
    report = compliance_engine.generate_report(session_id)
    return {"success": True, "risk_score": report.overall_risk_score}

@router.post("/recommendations")
async def get_recommendations(data: Dict[str, Any]):
    """Generates recommendations for a set of violations."""
    session_id = data.get("session_id")
    report = compliance_engine.generate_report(session_id)
    recommendations = rec_engine.generate_recommendations(report.active_violations)
    return {"success": True, "recommendations": recommendations}

@router.get("/status")
async def get_status():
    """Real-time compliance engine status."""
    return {"status": "Active", "engine": "RealtimeComplianceEngine v1.0"}
