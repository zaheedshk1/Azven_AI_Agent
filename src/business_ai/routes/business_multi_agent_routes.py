from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any, Optional
from src.business_ai.services.business_multi_agent_service import BusinessMultiAgentService

router = APIRouter(prefix="/business/multi-agent", tags=["Business Multi-Agent Coordination"])
service = BusinessMultiAgentService()

@router.post("/orchestrate")
async def orchestrate_business(session_id: str, data: Dict[str, Any] = Body(...)):
    """Orchestrates business agents for a given session."""
    try:
        return service.orchestrate_business(session_id, data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/conflicts/resolve")
async def resolve_conflicts(conflicts: List[Dict[str, Any]] = Body(...)):
    """Resolves conflicts between business agents."""
    try:
        return service.resolve_business_conflicts(conflicts)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/revenue/optimize")
async def optimize_revenue(current_state: Dict[str, Any] = Body(...)):
    """Optimizes revenue across business domains."""
    try:
        return service.optimize_revenue(current_state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recommendations/sync")
async def sync_recommendations(recommendations: List[Dict[str, Any]] = Body(...)):
    """Synchronizes recommendations across business agents."""
    try:
        return service.sync_recommendations(recommendations)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/traces/federated")
async def get_federated_traces(traces: List[Dict[str, Any]] = Body(...)):
    """Federates traces from multiple business agents."""
    try:
        return service.get_federated_traces(traces)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/executive/reasoning")
async def get_executive_reasoning(decisions: List[Dict[str, Any]] = Body(...)):
    """Generates executive-level reasoning for business decisions."""
    try:
        return service.get_executive_reasoning(decisions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/client/adapt/{client_id}")
async def adapt_to_client(client_id: str, responsiveness: str = "HIGH"):
    """Adapts business strategy to client behavior."""
    try:
        return service.adapt_to_client(client_id, {"responsiveness": responsiveness})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/consensus")
async def reach_consensus(agents: List[str] = Body(...), topic: str = "STRATEGIC_DIRECTION"):
    """Reaches consensus between agents on a business topic."""
    try:
        return service.reach_consensus(agents, topic)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
