from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.builder_ai.services.builder_semantic_service import BuilderSemanticService
from src.builder_ai.models.builder_models import (
    AgentType, CoordinationMessage, ExecutionConflict
)

router = APIRouter(prefix="/builder/multi-agent", tags=["builder-multi-agent-coordination"])
service = BuilderSemanticService()

@router.post("/analyze")
async def analyze_coordination(source_agent: AgentType, event_data: Dict[str, Any]):
    """Provides comprehensive multi-agent coordination analysis."""
    try:
        return service.analyze_multi_agent_coordination(source_agent, event_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sync")
async def sync_state(message: CoordinationMessage):
    """Synchronizes state across agents."""
    try:
        return service.sync_multi_agent_state(message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/consensus")
async def seek_consensus(proposal: Dict[str, Any], stakeholders: List[AgentType]):
    """Manages cross-agent consensus."""
    try:
        return service.seek_multi_agent_consensus(proposal, stakeholders)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/conflicts")
async def resolve_conflicts(conflicts: List[ExecutionConflict]):
    """Resolves cross-agent priority conflicts."""
    try:
        return service.resolve_multi_agent_conflicts(conflicts)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recovery")
async def coordinate_recovery(delay_event: Dict[str, Any]):
    """Coordinates multi-agent recovery strategy."""
    try:
        return service.coordinate_multi_agent_recovery(delay_event)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/live")
async def get_dashboard(session_id: str = "default"):
    """Returns multi-agent coordination dashboard data."""
    try:
        return service.get_multi_agent_dashboard(session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces")
async def get_traces(session_id: str = "default"):
    """Returns multi-agent coordination traces."""
    try:
        # Reusing dashboard data for demo traces
        data = service.get_multi_agent_dashboard(session_id)
        return {"traces": data.get("coordination_activity", [])}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
