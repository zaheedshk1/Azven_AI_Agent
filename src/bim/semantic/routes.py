from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.bim_semantic_orchestrator import BIMSemanticOrchestrator

router = APIRouter(prefix="/bim/semantic", tags=["BIM Semantic Layer"])
orchestrator = BIMSemanticOrchestrator()

@router.post("/analyze")
async def analyze_bim_semantics(data: Dict[str, Any]):
    """Full architectural semantic building interpretation."""
    try:
        return orchestrator.analyze_semantics(data).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/spaces")
async def extract_semantic_spaces(data: Dict[str, Any]):
    """Targeted space function and zoning interpretation."""
    try:
        result = orchestrator.analyze_semantics(data)
        return {"spaces": [s.model_dump() for s in result.spaces]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/circulation")
async def extract_semantic_circulation(data: Dict[str, Any]):
    """Targeted movement and path interpretation."""
    try:
        result = orchestrator.analyze_semantics(data)
        return {"circulation_paths": [c.model_dump() for c in result.circulation_paths]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/zoning")
async def extract_semantic_zoning(data: Dict[str, Any]):
    """Targeted zone hierarchy generation."""
    try:
        result = orchestrator.analyze_semantics(data)
        return {"zones": [z.model_dump() for z in result.zones]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/relationships")
async def extract_semantic_relationships(data: Dict[str, Any]):
    """Targeted semantic relationship mapping."""
    try:
        result = orchestrator.analyze_semantics(data)
        return {"semantic_relationships": [r.model_dump() for r in result.relationships]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_semantic_status():
    """BIM Semantic engine status."""
    return {"status": "BIM Semantic Layer Active", "domain": "bim", "version": "1.0.0"}
