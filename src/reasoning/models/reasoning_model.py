from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class ReasoningStep(BaseModel):
    step_number: int
    description: str
    rule_id: Optional[str] = None
    node_id: Optional[str] = None
    evidence: Dict[str, Any] = Field(default_factory=dict)

class ReasoningModel(BaseModel):
    reasoning_id: str
    input_data: Dict[str, Any]
    steps: List[ReasoningStep] = Field(default_factory=list)
    confidence: float
    reasoning_depth: int
    timestamp: datetime = Field(default_factory=datetime.utcnow)
