from pydantic import BaseModel, Field
from typing import List, Dict, Any

class RecommendationItem(BaseModel):
    type: str # PRIMARY_FIX, SECONDARY_FIX, OPTIMIZATION
    action: str
    impact: str
    reason: str

class RecommendationModel(BaseModel):
    recommendations: List[RecommendationItem] = Field(default_factory=list)
    total_recommendations: int
