from pydantic import BaseModel, Field
from typing import List, Dict, Any

class ArbitrationModel(BaseModel):
    arbitration_id: str
    competing_priorities: List[str]
    winning_priority: str
    decision_logic: str
    arbitration_trace: List[str] = Field(default_factory=list)
    confidence: float
