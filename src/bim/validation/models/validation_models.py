from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class BIMRuleViolation(BaseModel):
    violation_id: str
    element_id: str
    semantic_type: str
    rule_id: str
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    message: str
    reasoning_trace: List[str] = Field(default_factory=list)
    fix_recommendation: Optional[str] = None

class BIMComplianceScore(BaseModel):
    overall_score: float # 0-100
    accessibility_index: float
    fire_safety_index: float
    spatial_efficiency_index: float

class BIMRecommendation(BaseModel):
    element_id: str
    type: str # FIX, OPTIMIZATION
    description: str
    impact: str
    priority: str

class BIMAccessibilityResult(BaseModel):
    status: str
    score: float
    violations: List[BIMRuleViolation] = Field(default_factory=list)

class BIMFireSafetyResult(BaseModel):
    status: str
    score: float
    violations: List[BIMRuleViolation] = Field(default_factory=list)

class BIMEgressResult(BaseModel):
    status: str
    score: float
    violations: List[BIMRuleViolation] = Field(default_factory=list)

class BIMOccupancyResult(BaseModel):
    status: str
    occupant_load: int
    exit_capacity_required: float
    exit_capacity_actual: float
    violations: List[BIMRuleViolation] = Field(default_factory=list)

class BIMValidationTrace(BaseModel):
    step: str
    input: str
    logic: str
    result: str

class BIMValidationResult(BaseModel):
    status: str
    compliance_score: BIMComplianceScore
    violations: List[BIMRuleViolation]
    recommendations: List[BIMRecommendation]
    traces: List[BIMValidationTrace] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class BIMValidationRequest(BaseModel):
    project_id: str
    ifc_data: Dict[str, Any]
    jurisdiction: str = "GLOBAL"
    occupancy_type: str = "RESIDENTIAL"
