from pydantic import BaseModel, Field
from typing import List, Dict, Any

class MultiFloorScoreModel(BaseModel):
    vertical_circulation_score: float
    evacuation_readiness_score: float
    accessibility_score: float
    tower_efficiency_score: float
    multifloor_intelligence_score: float
    overall_score: float
    recommendations: List[str] = Field(default_factory=list)
