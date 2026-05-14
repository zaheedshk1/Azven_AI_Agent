from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from src.validation.services.validation_service import ValidationService
from src.validation.models.validation_models import ValidationDomain

router = APIRouter(prefix="/validation", tags=["AI Validation Infrastructure"])
service = ValidationService()

@router.post("/session/create")
async def create_session(dataset_id: str, domain: ValidationDomain):
    """Creates a new validation session."""
    try:
        return service.create_session(dataset_id, domain)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """Retrieves a validation session by ID."""
    session = service.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.post("/execute")
async def execute_validation(session_id: str, data: Dict[str, Any] = Body(...)):
    """Executes validation for a session."""
    try:
        return service.execute_validation(session_id, data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/score")
async def score_performance(dimensions: Dict[str, float] = Body(...)):
    """Calculates AI confidence score."""
    try:
        return service.score_performance(dimensions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/failures")
async def log_failure(failure_type: str, description: str, impact: str, severity: str, trace_id: str):
    """Logs an AI failure."""
    try:
        return service.log_failure(failure_type, description, impact, severity, trace_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/regression/check")
async def check_regression(prev_score: float, curr_score: float, new_failures: List[Dict[str, Any]] = Body(...)):
    """Checks for performance regression."""
    try:
        return service.check_regression(prev_score, curr_score, new_failures)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces/{session_id}")
async def get_traces(session_id: str):
    """Retrieves validation traces for a session."""
    try:
        return service.get_traces(session_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/metrics")
async def get_metrics():
    """Retrieves high-level validation metrics."""
    try:
        return service.get_metrics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/consensus")
async def reach_consensus(findings: Dict[str, Any] = Body(...)):
    """Reaches consensus between multiple validation findings."""
    try:
        return service.reach_consensus(findings)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class IngestRequest(BaseModel):
    project_type: str
    domain: ValidationDomain
    expected: Dict[str, Any]

@router.post("/dataset/ingest")
async def ingest_dataset(request: IngestRequest):
    """Ingests a new dataset for validation."""
    try:
        return service.ingest_dataset(request.project_type, request.domain, request.expected)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
