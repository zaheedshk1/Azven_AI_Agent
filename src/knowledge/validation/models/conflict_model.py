from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class ConflictModel(BaseModel):
    conflict_id: str
    rule_a: str
    rule_b: str
    parameter: str  # The specific field/constraint that conflicts (e.g. min_width)
    severity: str  # HIGH, MEDIUM, LOW
    winner: Optional[str] = None  # The rule ID that takes precedence
    jurisdiction_priority: bool = False
    reason: str
    metadata: Dict[str, Any] = Field(default_factory=dict)
