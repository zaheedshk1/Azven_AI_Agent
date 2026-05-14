from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.correction_orchestrator import CorrectionOrchestrator

router = APIRouter(prefix="/correction", tags=["Self-Correction Engine"])
orchestrator = CorrectionOrchestrator()

@router.post("/analyze")
async def analyze_failure(data: Dict[str, Any]):
    """Analyzes a result for potential failures and root causes."""
    try:
        component = data.get("component", "Unknown")
        result = data.get("result", {})
        return orchestrator.analyze_and_correct(component, result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recover")
async def recover_workflow(data: Dict[str, Any]):
    """Initiates and executes a recovery workflow."""
    return await analyze_failure(data)

@router.post("/retry")
async def retry_operation(data: Dict[str, Any]):
    """Specific retry action."""
    return await analyze_failure(data)

@router.post("/rollback")
async def rollback_workflow(data: Dict[str, Any]):
    """Specific rollback action."""
    # Simulation
    return {"status": "ROLLBACK_EXECUTED", "target_state": data.get("target_state", "LAST_VALID")}

@router.post("/escalate")
async def escalate_failure(data: Dict[str, Any]):
    """Escalates a persistent failure."""
    failure_id = data.get("failure_id")
    return orchestrator.escalate_failure(failure_id)

@router.get("/status")
async def get_correction_status():
    """Self-Correction engine status and history."""
    return orchestrator.get_status()

@router.get("/history")
async def get_correction_history():
    """Returns the history of corrections."""
    return orchestrator.history
