import os
import uuid
import re
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse
from config.settings import API_VERSION, DB_PATH, LOG_DIR
from backend.logs.error_logger import log_error, safe_error_response
from src.agents.orchestrator import AgentOrchestrator
from src.agents.registry import agent_registry
from backend.logs.logger import log_validation
from src.api.schemas import (
    QueryRequest, ValidationResponse, ExplainRequest, HealthResponse,
    BatchValidationRequest, BatchValidationResponse, ApiResponse
)
from src.core.project.context import ProjectContext
from src.core.project.batch_validator import BatchValidator
from src.core.contracts.types import VerdictResult
from src.core.report.generator import ReportGenerator

router = APIRouter()

# Initialize the new Agent Orchestrator (Multi-Agent Architecture)
agent_orchestrator = AgentOrchestrator()

# Keep secondary components for specialized logic (like batch validation)
batch_validator = BatchValidator(agent_orchestrator.core_orchestrator)
report_generator = ReportGenerator()

@router.post("/query", response_model=ApiResponse)
async def query_pipeline(request: QueryRequest):
    """Full pipeline: Parser -> Jurisdiction -> Rule Engine -> LLM Explanation"""
    try:
        result = agent_orchestrator.validate_query(request.query, session_id=request.session_id)
        return {"success": True, "data": result, "error": None}
    except Exception as e:
        log_error(
            message=str(e), 
            error_type="QUERY_PIPELINE_ERROR", 
            endpoint="/query", 
            exception=e
        )
        return safe_error_response("Failed to process query")

@router.post("/validate", response_model=ApiResponse)
async def validate_only(request: QueryRequest):
    """Rule engine only: Parser -> Jurisdiction -> Rule Engine (No LLM)"""
    try:
        result = agent_orchestrator.route("validation", {
            "query": request.query,
            "session_id": request.session_id,
            "include_explanation": False
        })
        return {"success": True, "data": result, "error": None}
    except Exception as e:
        log_error(
            message=str(e), 
            error_type="VALIDATE_ONLY_ERROR", 
            endpoint="/validate", 
            exception=e
        )
        return safe_error_response("Failed to validate")

@router.post("/explain", response_model=ApiResponse)
async def explain_only(request: ExplainRequest):
    """Explanation layer only: Requires verdict and clauses"""
    try:
        # Reconstruct VerdictResult for the explainer
        verdict = VerdictResult(
            is_allowed=request.verdict_is_allowed,
            reason=request.verdict_reason
        )
        
        explanation_data = agent_orchestrator.core_orchestrator.explainer.explain(
            query=request.query,
            clauses=request.clauses,
            verdict=verdict
        )
        
        # We use the assembler to maintain consistent output format
        from src.core.contracts.types import FinalResponse
        response = FinalResponse(
            content=explanation_data["explanation"],
            sources=request.clauses,
            verdict=verdict,
            explanation=explanation_data["explanation"],
            recommendation=explanation_data["recommendation"],
            metadata={"mode": "explain_only"}
        )
        result = agent_orchestrator.core_orchestrator.assembler.assemble(response)
        return {"success": True, "data": result, "error": None}
    except Exception as e:
        log_error(
            message=str(e), 
            error_type="EXPLAIN_ONLY_ERROR", 
            endpoint="/explain", 
            exception=e
        )
        return safe_error_response("Failed to generate explanation")

@router.get("/health", response_model=ApiResponse)
async def health_check():
    """Enhanced health diagnostics for production monitoring."""
    try:
        # Check DB status
        db_status = "connected" if os.path.exists(DB_PATH) else "disconnected"
        
        # Check Logging status
        log_status = "active" if os.path.isdir(LOG_DIR) else "inactive"
        
        # Check Agents status
        registered_agents = agent_registry.list_agents()
        
        return {
            "success": True, 
            "data": {
                "status": "ok",
                "database": db_status,
                "logging": log_status,
                "agents": registered_agents,
                "version": API_VERSION
            }, 
            "error": None
        }
    except Exception as e:
        return {"success": False, "data": None, "error": str(e)}

@router.post("/project/validate", response_model=ApiResponse)
async def validate_project_batch(request: BatchValidationRequest):
    """Batch validation: Multiple items validated against a shared ProjectContext"""
    try:
        request_id = str(uuid.uuid4())
        
        context = ProjectContext(
            project_name=request.context.project_name,
            building_type=request.context.building_type,
            jurisdiction=request.context.jurisdiction,
            occupancy=request.context.occupancy,
            metadata=request.context.metadata
        )
        
        results = batch_validator.validate_project(context, request.items)
        
        # --- PHASE 14: LOGGING & DB AUDIT (Delegated to AuditAgent) ---
        for item, res in zip(request.items, results):
            match = re.search(r"(\d+)", item)
            value = int(match.group(1)) if match else 0

            db_record = {
                "request_id": request_id,
                "project_name": context.project_name,
                "corridor_width": value,
                "occupancy": context.occupancy,
                "jurisdiction": context.jurisdiction,
                "verdict": res.verdict,
                "recommendation": res.recommendation,
                "rules_applied": res.metadata.get("applied_rules", []),
                "timestamp": datetime.now().isoformat()
            }
            
            log_record = {
                "request_id": request_id,
                "project_name": context.project_name,
                "input": {
                    "corridor_width": value,
                    "occupancy": context.occupancy,
                    "jurisdiction": context.jurisdiction
                },
                "output": {
                    "verdict": res.verdict,
                    "recommendation": res.recommendation,
                    "rules_applied": res.metadata.get("applied_rules", [])
                }
            }

            # Delegate to AuditAgent
            agent_orchestrator.audit_record(db_record, log_record)
        # ------------------------------------
        
        return {
            "success": True,
            "data": {
                "project_name": context.project_name,
                "results": results
            },
            "error": None
        }
    except Exception as e:
        log_error(
            message=str(e), 
            error_type="BATCH_VALIDATE_ERROR", 
            endpoint="/project/validate", 
            exception=e
        )
        return safe_error_response("Failed to process batch validation")

@router.post("/project/report")
async def generate_project_report(request: BatchValidationRequest):
    """Generate professional PDF report for the project"""
    try:
        context = ProjectContext(
            project_name=request.context.project_name,
            building_type=request.context.building_type,
            jurisdiction=request.context.jurisdiction,
            occupancy=request.context.occupancy,
            metadata=request.context.metadata
        )
        
        # 1. Run batch validation
        results = batch_validator.validate_project(context, request.items)
        
        # 2. Generate PDF
        filepath = report_generator.generate(context, results, request.items)
        
        return FileResponse(
            filepath, 
            media_type='application/pdf', 
            filename=os.path.basename(filepath)
        )
    except Exception as e:
        log_error(
            message=str(e), 
            error_type="REPORT_GENERATION_ERROR", 
            endpoint="/project/report", 
            exception=e
        )
        return safe_error_response("Failed to generate report")

@router.get("/history", response_model=ApiResponse)
async def get_history(
    project_name: Optional[str] = None,
    verdict: Optional[str] = None,
    jurisdiction: Optional[str] = None
):
    """Retrieve validation history with optional filters."""
    try:
        # Delegate to HistoryAgent
        records = agent_orchestrator.get_history({
            "project_name": project_name,
            "verdict": verdict,
            "jurisdiction": jurisdiction
        })
        return {
            "success": True,
            "data": {
                "total": len(records),
                "records": records
            },
            "error": None
        }
    except Exception as e:
        log_error(
            message=str(e), 
            error_type="GET_HISTORY_ERROR", 
            endpoint="/history", 
            exception=e
        )
        return safe_error_response("Failed to retrieve history")

@router.get("/history/{request_id}", response_model=ApiResponse)
async def get_history_by_id(request_id: str):
    """Retrieve a single validation record by its request_id."""
    try:
        # Delegate to HistoryAgent
        record = agent_orchestrator.get_history_by_id(request_id)
        if not record:
            raise HTTPException(status_code=404, detail=f"Record with request_id {request_id} not found")
        
        return {"success": True, "data": record, "error": None}
    except HTTPException as he:
        raise he
    except Exception as e:
        log_error(
            message=str(e), 
            error_type="GET_HISTORY_BY_ID_ERROR", 
            endpoint=f"/history/{request_id}", 
            request_id=request_id,
            exception=e
        )
        return safe_error_response("Failed to retrieve record", request_id=request_id)
