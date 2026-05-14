from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ContextModel(BaseModel):
    risk_level: str # HIGH, MEDIUM, LOW
    evacuation_priority: str # CRITICAL, HIGH, STANDARD
    fire_safety_sensitivity: str # HIGH, MEDIUM, LOW
    accessibility_priority: str # MANDATORY, HIGH, OPTIONAL
    metadata: Dict[str, Any] = Field(default_factory=dict)
