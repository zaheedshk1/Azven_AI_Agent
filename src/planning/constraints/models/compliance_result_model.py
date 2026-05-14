from pydantic import BaseModel, Field
from typing import List, Dict, Any
from src.planning.constraints.models.constraint_model import ConstraintViolation

class ComplianceResult(BaseModel):
    project_id: str
    overall_score: float # 0.0 to 1.0
    dimensional_score: float
    occupancy_score: float
    accessibility_score: float
    egress_score: float
    violations: List[ConstraintViolation] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    timestamp: str
