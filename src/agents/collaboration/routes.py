from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.collaboration_orchestrator import CollaborationOrchestrator

router = APIRouter(prefix="/agents", tags=["Agent Collaboration Protocol"])
orchestrator = CollaborationOrchestrator()

@router.post("/collaborate")
async def agent_collaborate(request: Dict[str, Any]):
    """Orchestrates deterministic multi-agent collaboration."""
    try:
        intent = request.get("intent", "GENERAL")
        payload = request.get("payload", {})
        return orchestrator.collaborate(intent, payload)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/workflow")
async def agent_workflow(request: Dict[str, Any]):
    """Specific workflow execution (routed via collaborate)."""
    return await agent_collaborate(request)

@router.get("/registry")
async def get_agent_registry():
    """Returns collaboration metadata for all registered agents."""
    agent_ids = orchestrator.registry.list_all_agent_ids()
    return {aid: orchestrator.registry.get_metadata(aid) for aid in agent_ids}

@router.get("/status")
async def get_collaboration_status():
    """Agent collaboration system status."""
    return {
        "status": "Agent Collaboration Protocol Active",
        "orchestrator": "CollaborationOrchestrator",
        "registered_agents": orchestrator.registry.list_all_agent_ids()
    }

@router.post("/memory")
async def agent_memory_access(request: Dict[str, Any]):
    """Direct access to the shared memory bus (for debugging)."""
    action = request.get("action", "GET_ALL")
    if action == "GET_ALL":
        return orchestrator.memory_bus.get_all()
    elif action == "PUSH":
        orchestrator.memory_bus.push(request["key"], request["value"], request.get("source", "API"))
        return {"status": "success"}
    return {"error": "Invalid action"}
