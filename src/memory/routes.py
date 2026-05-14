from fastapi import APIRouter, HTTPException
from typing import Any, Dict, List
from .engine.memory_orchestrator import MemoryOrchestrator
from .models.memory_models import MemoryQuery, MemoryCategory

router = APIRouter(prefix="/memory", tags=["Long-Term Memory System"])
orchestrator = MemoryOrchestrator()

@router.post("/store")
async def store_memory(data: Dict[str, Any]):
    """Stores a deterministic memory record."""
    try:
        project_id = data.get("project_id")
        category = MemoryCategory(data.get("category"))
        record_data = data.get("data", {})
        priority = data.get("priority", "MEDIUM")
        workflow_id = data.get("workflow_id")
        
        return orchestrator.store(
            project_id=project_id,
            category=category,
            data=record_data,
            priority=priority,
            workflow_id=workflow_id
        ).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/query")
async def query_memory(request: MemoryQuery):
    """Deterministic querying of architectural memory."""
    try:
        return orchestrator.query(request).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/snapshot")
async def create_snapshot(data: Dict[str, Any]):
    """Captures a full project intelligence snapshot."""
    try:
        project_id = data.get("project_id")
        return orchestrator.create_snapshot(project_id).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/validate")
async def validate_memory():
    """Ensures memory integrity and consistency."""
    try:
        return orchestrator.validate().model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/project/{project_id}")
async def get_project_memory(project_id: str):
    """Retrieves full project memory history."""
    try:
        return {"project_id": project_id, "history": [r.model_dump() for r in orchestrator.project_engine.get_project_history(project_id)]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/workflow/{workflow_id}")
async def get_workflow_memory(workflow_id: str):
    """Retrieves full workflow execution history."""
    try:
        return {"workflow_id": workflow_id, "events": [r.model_dump() for r in orchestrator.workflow_engine.get_workflow_history(workflow_id)]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history")
async def get_all_history():
    """Returns general memory status and record counts."""
    return orchestrator.get_status()

@router.get("/status")
async def get_memory_status():
    """Long-term memory system status."""
    return orchestrator.get_status()
