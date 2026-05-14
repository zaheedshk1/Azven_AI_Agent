from pydantic import BaseModel, Field
from typing import List, Dict, Any

class AccessibilityCheck(BaseModel):
    element: str
    requirement: str
    is_compliant: bool
    details: str

class AccessibilityResult(BaseModel):
    is_fully_compliant: bool
    score: float
    checks: List[AccessibilityCheck]
    violations: List[str] = Field(default_factory=list)
