from pydantic import BaseModel, Field
from typing import List, Dict, Any

class LayoutScoreModel(BaseModel):
    intelligence_score: float
    functionality_score: float
    efficiency_score: float
    daylight_score: float
    ventilation_score: float
    overall_score: float
    confidence_score: float
    optimization_recommendations: List[str] = Field(default_factory=list)
