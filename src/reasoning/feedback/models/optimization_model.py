from pydantic import BaseModel, Field
from typing import List, Dict, Any
from datetime import datetime

class OptimizationModel(BaseModel):
    strategy_id: str
    description: str
    improvement_metrics: Dict[str, float]
    applied_at: datetime = Field(default_factory=datetime.utcnow)
    traceability_log: List[str] = Field(default_factory=list)
