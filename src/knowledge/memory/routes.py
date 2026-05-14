from fastapi import APIRouter, HTTPException, Path
from typing import List, Dict, Any, Optional
from src.knowledge.memory.engine.memory_engine import MemoryEngine
from src.knowledge.memory.engine.integrity_validator import IntegrityValidator

router = APIRouter(prefix="/memory", tags=["Knowledge Memory Management"])
memory_engine = MemoryEngine()
validator = IntegrityValidator(
    memory_store=memory_engine.store,
    retrieval_engine=memory_engine.retrieval_engine,
    semantic_engine=memory_engine.semantic_engine
)

@router.get("/status")
async def get_memory_status():
    """Returns the general status and health of the memory system."""
    try:
        status = memory_engine.get_status()
        return {"status": "success", "data": status}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/stats")
async def get_memory_stats():
    """Returns detailed metrics for the knowledge memory."""
    try:
        entries = memory_engine.store.list_entries()
        stats = {
            "total_knowledge_entries": len(entries),
            "by_type": {
                "RULE": len([e for e in entries if e.knowledge_type == "RULE"]),
                "CONCEPT": len([e for e in entries if e.knowledge_type == "CONCEPT"])
            },
            "embedding_references_count": sum(len(e.embedding_refs) for e in entries),
            "graph_references_count": sum(len(e.graph_refs) for e in entries),
            "version_distribution": _get_version_dist(entries)
        }
        return {"status": "success", "stats": stats}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def _get_version_dist(entries):
    dist = {}
    for e in entries:
        dist[e.version] = dist.get(e.version, 0) + 1
    return dist

@router.post("/sync")
async def sync_memory():
    """Synchronizes knowledge sources into persistent memory."""
    try:
        results = memory_engine.sync_memory()
        return {"status": "success", "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/validate")
async def validate_memory():
    """Performs integrity checks on the memory store."""
    try:
        results = validator.validate_all()
        return {"status": "success", "validation": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/versions")
async def get_memory_versions():
    """Returns version tracking information for all memory entries."""
    entries = memory_engine.store.list_entries()
    return {
        "status": "success",
        "versions": [
            {
                "memory_id": e.memory_id,
                "type": e.knowledge_type,
                "version": e.version,
                "updated_at": e.updated_at
            } for e in entries
        ]
    }

@router.get("/entry/{memory_id}")
async def get_memory_entry(memory_id: str = Path(..., description="ID of the memory entry")):
    """Retrieves a specific memory entry."""
    entry = memory_engine.store.get_entry(memory_id)
    if not entry:
        raise HTTPException(status_code=404, detail=f"Memory entry {memory_id} not found.")
    return {"status": "success", "entry": entry}
