from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.optimization_orchestrator import OptimizationOrchestrator

router = APIRouter(prefix="/optimization", tags=["Layout Optimization"])
orchestrator = OptimizationOrchestrator()

@router.post("/analyze")
async def analyze_layout_optimization(data: Dict[str, Any]):
    """Full multi-factor layout optimization analysis."""
    try:
        return orchestrator.analyze_layout(data).model_dump()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/layout")
async def optimize_layout(data: Dict[str, Any]):
    """Targeted layout efficiency and dead space analysis."""
    try:
        elements = data.get("elements", [])
        dead_space_report = orchestrator.dead_space.detect(elements)
        recs = orchestrator.dead_space.generate_recommendations(dead_space_report)
        return {
            "dead_space": dead_space_report.model_dump(),
            "recommendations": [r.model_dump() for r in recs]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/circulation")
async def optimize_circulation(data: Dict[str, Any]):
    """Targeted circulation and safety optimization."""
    try:
        paths = data.get("paths", [])
        score = orchestrator.circulation.evaluate(paths)
        recs = orchestrator.circulation.generate_recommendations(score)
        return {
            "circulation_score": score.model_dump(),
            "recommendations": [r.model_dump() for r in recs]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/accessibility")
async def optimize_accessibility(data: Dict[str, Any]):
    """Targeted accessibility and barrier-free optimization."""
    try:
        elements = data.get("elements", [])
        score = orchestrator.accessibility.evaluate(elements)
        recs = orchestrator.accessibility.generate_recommendations(score)
        return {
            "accessibility_score": score.model_dump(),
            "recommendations": [r.model_dump() for r in recs]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_optimization_status():
    """Optimization engine status."""
    return {"status": "Layout Optimization Engine Active", "domain": "spatial", "version": "1.0.0"}
