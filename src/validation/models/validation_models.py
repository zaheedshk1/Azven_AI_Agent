from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
import uuid

class ValidationStatus(str, Enum):
    CREATED = "CREATED"
    RUNNING = "RUNNING"
    VALIDATED = "VALIDATED"
    FAILED = "FAILED"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"
    REGRESSION_DETECTED = "REGRESSION_DETECTED"
    APPROVED = "APPROVED"

class ValidationSeverity(str, Enum):
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class ValidationDomain(str, Enum):
    GEOMETRY = "GEOMETRY"
    COMPLIANCE = "COMPLIANCE"
    PROCUREMENT = "PROCUREMENT"
    BUILDER = "BUILDER"
    BUSINESS = "BUSINESS"
    REASONING = "REASONING"
    RECOMMENDATION = "RECOMMENDATION"
    MULTI_AGENT = "MULTI_AGENT"

class ValidationDataset(BaseModel):
    dataset_id: str
    project_type: str
    validation_type: ValidationDomain
    file_path: Optional[str] = None
    expected_result: Dict[str, Any]
    metadata: Dict[str, Any] = {}
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class ValidationScore(BaseModel):
    score: float # 0-100
    risk_level: str # LOW, MEDIUM, HIGH, CRITICAL
    trust_level: str # VETTED, EXPERIMENTAL, UNTRUSTED
    validation_grade: str # A, B, C, D, F
    production_readiness: bool
    dimensions: Dict[str, float] # e.g., {"geometry_accuracy": 95.0}

class ValidationFailure(BaseModel):
    id: str = Field(default_factory=lambda: f"FAIL_{uuid.uuid4().hex[:6]}")
    severity: ValidationSeverity
    failure_type: str # PARSING, REASONING, COMPLIANCE, etc.
    description: str
    impact: str
    trace_id: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ValidationTrace(BaseModel):
    id: str
    session_id: str
    input_source: str
    engines_involved: List[str]
    validation_sequence: List[str]
    reasoning_chain: List[str]
    scoring_explanation: str
    conflict_analysis: Optional[str] = None
    final_decision_logic: str
    confidence_justification: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ValidationResult(BaseModel):
    session_id: str
    status: ValidationStatus
    score: ValidationScore
    failures: List[ValidationFailure]
    trace_id: str
    execution_time_ms: float
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ValidationSession(BaseModel):
    id: str
    dataset_id: str
    status: ValidationStatus
    domain: ValidationDomain
    results: Optional[ValidationResult] = None
    started_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    completed_at: Optional[str] = None

class ValidationMetrics(BaseModel):
    total_sessions: int
    success_rate: float
    avg_confidence_score: float
    critical_failures_count: int
    regression_count: int
    domain_performance: Dict[ValidationDomain, float]

class ValidationConsensus(BaseModel):
    aggregator_id: str
    findings: Dict[str, Any] # engine_name -> finding
    consensus_score: float
    final_trust_score: float
    unified_result: str
    conflicts_resolved: List[str]

class RegressionReport(BaseModel):
    id: str
    previous_session_id: str
    current_session_id: str
    confidence_delta: float
    new_failures: List[ValidationFailure]
    is_regression: bool
    description: str

class ValidationAudit(BaseModel):
    audit_id: str
    session_id: str
    reviewer_notes: Optional[str] = None
    validation_status: ValidationStatus
    compliance_signature: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
