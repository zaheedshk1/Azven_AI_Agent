from pydantic import BaseModel, Field
from typing import List, Dict, Any

class EgressPath(BaseModel):
    id: str
    starting_floor: int
    ending_floor: int
    is_continuous: bool
    width: float
    violations: List[str] = Field(default_factory=list)

class EvacuationModel(BaseModel):
    paths: List[EgressPath]
    readiness_score: float
    bottlenecks: List[str] = Field(default_factory=list)
    is_fully_compliant: bool
