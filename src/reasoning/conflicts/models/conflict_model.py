from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ConflictResolutionModel(BaseModel):
    conflict_id: str
    rule_a: str
    rule_b: str
    nature: str # RULE_CONTRADICTION, RECOMMENDATION_CONFLICT, JURISDICTION_OVERLAP
    winner: str
    precedence_reason: str
    impacted_dependencies: List[str] = Field(default_factory=list)
    resolution_strategy: str # JURISDICTION_PRIORITY, SAFETY_PRIORITY, COMPROMISE
