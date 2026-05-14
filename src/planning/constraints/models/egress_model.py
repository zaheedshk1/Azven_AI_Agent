from pydantic import BaseModel, Field
from typing import List, Dict, Any

class EgressAnalysis(BaseModel):
    max_travel_distance: float
    actual_max_distance: float
    has_dead_end: bool
    exit_access_count: int
    is_safe: bool
    bottlenecks: List[str] = Field(default_factory=list)

class EgressResult(BaseModel):
    analysis: EgressAnalysis
    compliance_score: float
    violations: List[str] = Field(default_factory=list)
