from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class RecommendationItem(BaseModel):
    recommendation_id: str
    type: str # FIX, OPTIMIZATION, SAFETY_IMPROVEMENT
    action: str
    reason: str
    priority: str # CRITICAL, HIGH, MEDIUM, LOW
    safety_priority_level: int # 1 to 7 (1 is highest: Life Safety)
    confidence_score: float
    historical_success_rate: float = 0.0
    impact_metrics: Dict[str, str] = Field(default_factory=dict) # e.g., spatial_impact: "LOW"
    rules_triggered: List[str] = Field(default_factory=list)
    explanation: str

class RecommendationModel(BaseModel):
    project_id: str
    recommendations: List[RecommendationItem] = Field(default_factory=list)
    total_count: int
    generated_at: datetime = Field(default_factory=datetime.utcnow)
