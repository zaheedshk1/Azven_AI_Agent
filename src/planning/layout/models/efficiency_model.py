from pydantic import BaseModel, Field
from typing import List, Dict, Any

class EfficiencyModel(BaseModel):
    usable_area_ratio: float # (Total - Circulation) / Total
    circulation_efficiency: float
    waste_zones: List[str] = Field(default_factory=list)
    score: float
    recommendations: List[str] = Field(default_factory=list)
