from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from enum import Enum

class AutonomousState(str, Enum):
    IDLE = "IDLE"
    ANALYZING = "ANALYZING"
    OPTIMIZING = "OPTIMIZING"
    RECOVERING = "RECOVERING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

class WorkflowStage(str, Enum):
    KNOWLEDGE_GATHERING = "KNOWLEDGE_GATHERING"
    PLANNING = "PLANNING"
    SPATIAL_ANALYSIS = "SPATIAL_ANALYSIS"
    BIM_COGNITION = "BIM_COGNITION"
    COMPLIANCE_VALIDATION = "COMPLIANCE_VALIDATION"
    OPTIMIZATION = "OPTIMIZATION"
    DECISION_SYNTHESIS = "DECISION_SYNTHESIS"

class AutonomousProject(BaseModel):
    project_id: str
    name: str
    context: Dict[str, Any]
    created_at: datetime = Field(default_factory=datetime.now)

class AutonomousDecision(BaseModel):
    decision_id: str
    agent_id: str
    reasoning_chain: List[str]
    rule_source: Optional[str] = None
    outcome: str
    impact: str

class DesignRecommendation(BaseModel):
    category: str
    description: str
    rationale: str
    priority: str

class AutonomousRisk(BaseModel):
    risk_type: str
    severity: str
    description: str
    affected_systems: List[str]

class IntelligenceTrace(BaseModel):
    trace_id: str
    workflow_steps: List[Dict[str, Any]]
    decisions: List[AutonomousDecision]
    timestamp: datetime = Field(default_factory=datetime.now)

class UnifiedIntelligenceResult(BaseModel):
    project_id: str
    compliance_status: str
    critical_risks: List[str]
    recommendations: List[DesignRecommendation]
    cost_impact: str
    reasoning_trace: List[str]
    autonomous_confidence: float
    metadata: Dict[str, Any] = {}

class OptimizationDecision(BaseModel):
    component: str
    original_state: Any
    optimized_state: Any
    improvement_metric: str

class CoordinationDecision(BaseModel):
    systems_involved: List[str]
    conflict_resolved: bool
    resolution_path: str

class RecoveryDecision(BaseModel):
    failure_type: str
    action_taken: str
    result: str

class AutonomousExecutionPlan(BaseModel):
    plan_id: str
    execution_order: List[str]
    parallel_groups: List[List[str]]
