from pydantic import BaseModel, Field
from typing import List, Dict, Any

class ExplanationModel(BaseModel):
    summary: str
    detailed_reasoning: List[str]
    cause_effect: Dict[str, Any] = Field(default_factory=dict)
    impact_level: str # HIGH, MEDIUM, LOW
