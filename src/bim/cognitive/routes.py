from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.bim_cognitive_orchestrator import BIMCognitiveOrchestrator
from .models.cognitive_models import BIMCognitiveRequest, BIMCognitiveResult

router = APIRouter(prefix="/bim/cognitive", tags=["BIM Cognitive Layer"])
orchestrator = BIMCognitiveOrchestrator()

@router.post("/analyze", response_model=BIMCognitiveResult)
async def analyze_bim_cognitive(request: BIMCognitiveRequest):
    """Full-building cognitive reasoning and risk intelligence."""
    try:
        return orchestrator.analyze_cognitive(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/risk")
async def analyze_bim_risk(request: BIMCognitiveRequest):
    """Targeted building-wide risk analysis."""
    try:
        result = orchestrator.analyze_cognitive(request)
        return {"risks": [r.model_dump() for r in result.risks]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/dependencies")
async def analyze_bim_dependencies(request: BIMCognitiveRequest):
    """Targeted system dependency reasoning."""
    try:
        result = orchestrator.analyze_cognitive(request)
        return {"dependencies": [d.model_dump() for d in result.dependencies]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/occupancy")
async def analyze_bim_occupancy(request: BIMCognitiveRequest):
    """Targeted occupancy and evacuation intelligence."""
    try:
        result = orchestrator.analyze_cognitive(request)
        return {"occupancy_intelligence": result.occupancy.model_dump() if result.occupancy else None}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/operations")
async def analyze_bim_operations(request: BIMCognitiveRequest):
    """Targeted operational and maintainability analysis."""
    try:
        result = orchestrator.analyze_cognitive(request)
        return {"operational_conflicts": [o.model_dump() for o in result.operations]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/failures")
async def analyze_bim_failures(request: BIMCognitiveRequest):
    """Targeted failure propagation reasoning."""
    try:
        result = orchestrator.analyze_cognitive(request)
        return {"failure_propagations": [f.model_dump() for f in result.failures]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_cognitive_status():
    """BIM Cognitive engine status and capabilities."""
    return orchestrator.get_status()
