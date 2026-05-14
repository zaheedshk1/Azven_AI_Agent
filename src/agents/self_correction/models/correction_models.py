from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from enum import Enum

class FailureType(str, Enum):
    DATA_MISSING = "DATA_MISSING"
    DEPENDENCY_ERROR = "DEPENDENCY_ERROR"
    PLANNING_ERROR = "PLANNING_ERROR"
    AGENT_CRASH = "AGENT_CRASH"
    TIMEOUT = "TIMEOUT"
    VALIDATION_FAIL = "VALIDATION_FAIL"
    SPATIAL_CONFLICT = "SPATIAL_CONFLICT"

class FailureSeverity(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class FailureEvent(BaseModel):
    failure_id: str
    failure_type: FailureType
    severity: FailureSeverity
    description: str
    source_component: str
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Dict[str, Any] = {}

class CorrectionAction(BaseModel):
    action_id: str
    action_type: str
    target_component: str
    payload: Dict[str, Any] = {}

class CorrectionPlan(BaseModel):
    plan_id: str
    failure_id: str
    steps: List[CorrectionAction]
    estimated_impact: str
    status: str = "PENDING"

class RetryPolicy(BaseModel):
    max_retry_count: int = 3
    retry_delay: int = 0  # in seconds
    current_attempt: int = 0

class RollbackAction(BaseModel):
    action_id: str
    description: str
    target_state: str

class EscalationDecision(BaseModel):
    decision_id: str
    severity: FailureSeverity
    recommendation: str
    assigned_to: str = "ARCHITECTURAL_REVIEW_TEAM"

class RecoveryState(str, Enum):
    INITIALIZING = "INITIALIZING"
    IN_PROGRESS = "IN_PROGRESS"
    RECOVERED = "RECOVERED"
    FAILED = "FAILED"
    ESCALATED = "ESCALATED"

class RecoveryWorkflow(BaseModel):
    recovery_id: str
    failure_id: str
    status: RecoveryState
    plan: Optional[CorrectionPlan] = None
    retry_status: Optional[RetryPolicy] = None
    started_at: datetime = Field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None

class RecoveryRisk(BaseModel):
    risk_id: str
    description: str
    severity: str

class CorrectionResult(BaseModel):
    recovery_id: str
    success: bool
    final_status: RecoveryState
    message: str

class FailureTrace(BaseModel):
    trace_id: str
    failure_id: str
    root_cause: str
    correction_steps_taken: List[str]
    final_outcome: str
    timestamp: datetime = Field(default_factory=datetime.now)
