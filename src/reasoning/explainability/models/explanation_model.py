from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ExplanationModel(BaseModel):
    explanation_id: str = Field(default_factory=lambda: "EXP-" + str(uuid.uuid4())[:8])
    summary: str
    detailed_reasoning: List[str]
    cause_effect: Dict[str, Any] = Field(default_factory=dict)
    impact_level: str # HIGH, MEDIUM, LOW
    metadata: Dict[str, Any] = Field(default_factory=dict)

import uuid
