from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
from enum import Enum

class RecommendationCategory(str, Enum):
    LAYOUT = "LAYOUT"
    CIRCULATION = "CIRCULATION"
    COMPLIANCE = "COMPLIANCE"
    ZONING = "ZONING"
    ACCESSIBILITY = "ACCESSIBILITY"
    COST = "COST"

class ImpactPrediction(BaseModel):
    compliance_gain: float = 0.0  # 0 to 1
    circulation_gain: float = 0.0
    risk_reduction: float = 0.0
    efficiency_gain: float = 0.0
    estimated_cost_impact: str = "LOW" # LOW, MEDIUM, HIGH

class ArchitecturalRecommendation(BaseModel):
    recommendation_id: str
    session_id: str
    category: RecommendationCategory
    priority: str # LOW, MEDIUM, HIGH, CRITICAL
    rank_score: float
    title: str
    problem_detected: str
    description: str
    affected_elements: List[str]
    suggested_modification: Dict[str, Any]
    expected_improvement: str
    impact: ImpactPrediction
    confidence_score: float
    reasoning_trace_id: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)

class RecommendationAnalysisReport(BaseModel):
    session_id: str
    summary: str
    recommendations: List[ArchitecturalRecommendation]
    overall_improvement_potential: float
    timestamp: datetime = Field(default_factory=datetime.now)
