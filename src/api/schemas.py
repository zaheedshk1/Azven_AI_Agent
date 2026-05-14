from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class QueryRequest(BaseModel):
    query: str
    session_id: Optional[str] = "default"

class ValidationResponse(BaseModel):
    verdict: str
    explanation: str
    recommendation: str
    citations: List[str]
    confidence: str
    version: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = {}

class ExplainRequest(BaseModel):
    query: str
    verdict_is_allowed: bool
    verdict_reason: str
    clauses: List[str]

class HealthResponse(BaseModel):
    status: str

class ProjectContextModel(BaseModel):
    project_name: str
    building_type: str
    jurisdiction: str
    occupancy: Optional[int] = None
    metadata: Optional[Dict[str, Any]] = {}

class BatchValidationRequest(BaseModel):
    context: ProjectContextModel
    items: List[str]

class BatchValidationResponse(BaseModel):
    project_name: str
    results: List[ValidationResponse]

class ApiResponse(BaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
