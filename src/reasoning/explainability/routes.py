from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any
from src.reasoning.explainability.engine.explainability_engine import ExplainabilityEngine

router = APIRouter(prefix="/explainability", tags=["explainability"])
engine = ExplainabilityEngine()

@router.post("/analyze")
async def analyze_decision(payload: Dict[str, Any]):
    """
    Generates a full explainability report for a decision.
    """
    decision_data = payload.get("decision_data", {})
    context = payload.get("context", {})
    try:
        report = engine.explain_decision(decision_data, context)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/audit/{project_id}")
async def get_audit_trail(project_id: str):
    """
    Retrieves the audit trail for a project.
    """
    logs = engine.auditor.get_audit_trail(project_id)
    return logs

@router.get("/trace/{trace_id}")
async def get_trace(trace_id: str):
    """
    Retrieves a specific trace (Mock implementation since we don't have a DB for traces yet).
    In a real system, this would fetch from explanation_store.py.
    """
    # For now, return a placeholder or error if not found in current session memory if we had it
    return {"trace_id": trace_id, "status": "Not persisted in this demo"}

@router.post("/visualize")
async def visualize_trace(trace_chain: List[str]):
    """
    Converts a trace chain into a visualization structure.
    """
    return engine.transparency.visualize_reasoning_flow(trace_chain)
