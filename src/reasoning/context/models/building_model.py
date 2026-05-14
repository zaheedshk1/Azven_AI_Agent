from pydantic import BaseModel, Field
from typing import List, Dict, Any

class BuildingModel(BaseModel):
    building_type: str
    primary_usage: str
    risk_profile: str
    key_priorities: List[str]
    context_constraints: Dict[str, Any] = Field(default_factory=dict)
