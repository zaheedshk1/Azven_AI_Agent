from pydantic import BaseModel, Field
from typing import List, Dict, Any

class OutcomeModel(BaseModel):
    recommendation_id: str
    success_count: int = 0
    failure_count: int = 0
    override_count: int = 0
    average_effectiveness: float = 0.0
    tags: List[str] = Field(default_factory=list)
