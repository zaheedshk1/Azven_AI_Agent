from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.bim_orchestrator import BIMOrchestrator

router = APIRouter(prefix="/bim", tags=["BIM Cognitive System"])
orchestrator = BIMOrchestrator()

@router.post("/parse")
async def parse_ifc(data: Dict[str, Any]):
    """Full IFC to BIM semantic processing."""
    try:
        return orchestrator.process_ifc(data).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/entities")
async def extract_entities(data: Dict[str, Any]):
    """Targeted IFC entity extraction and typing."""
    try:
        project = orchestrator.parser.parse_raw(data)
        typed_entities = orchestrator.entities.categorize_entities(project.entities)
        return {"entities": [e.model_dump() for e in typed_entities]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/relationships")
async def extract_relationships(data: Dict[str, Any]):
    """Targeted BIM relationship mapping."""
    try:
        project = orchestrator.parser.parse_raw(data)
        rel_map = orchestrator.relationships.map_relationships(project.relationships)
        return {"relationship_map": rel_map}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/graph")
async def build_bim_graph(data: Dict[str, Any]):
    """Targeted BIM semantic graph generation."""
    try:
        result = orchestrator.process_ifc(data)
        return {"graph": result.graph.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_bim_status():
    """BIM engine status."""
    return {"status": "BIM Cognitive Engine Active", "domain": "bim", "version": "1.0.0"}
