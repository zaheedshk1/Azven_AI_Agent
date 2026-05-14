from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class Constraint(BaseModel):
    constraint_id: str
    element: str
    rule_type: str # DIMENSION, OCCUPANCY, ACCESSIBILITY, EGRESS
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    unit: str = "mm"
    source: str = "NBC"
    description: str = ""

class ConstraintViolation(BaseModel):
    constraint_id: str
    element: str
    actual_value: Any
    expected_range: str
    severity: str # CRITICAL, HIGH, MEDIUM, LOW
    reason: str
