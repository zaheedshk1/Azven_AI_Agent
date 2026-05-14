from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class OptimizationRecommendation(BaseModel):
    recommendation_id: str
    type: str # e.g., "ADJACENCY", "CIRCULATION", "SPACE_USAGE", "SAFETY"
    detection: str
    impact: str
    recommendation: str
    priority: str # LOW, MEDIUM, HIGH, CRITICAL
    score_improvement: Optional[float] = None
    parameters: Dict[str, Any] = Field(default_factory=dict)

class LayoutScore(BaseModel):
    overall_score: float # 0-100
    efficiency_score: float
    adjacency_score: float
    circulation_score: float
    accessibility_score: float
    zoning_score: float

class SpatialEfficiencyMetrics(BaseModel):
    total_area_sqm: float
    usable_area_sqm: float
    circulation_area_sqm: float
    wasted_area_sqm: float
    efficiency_ratio: float # usable / total

class DeadSpaceReport(BaseModel):
    detected_pockets: List[Dict[str, Any]]
    total_wasted_sqm: float
    impact_level: str

class AdjacencyScore(BaseModel):
    score: float
    conflicts: List[str]
    optimization_potential: float

class CirculationScore(BaseModel):
    score: float
    bottlenecks: List[str]
    evacuation_safety_index: float

class AccessibilityScore(BaseModel):
    score: float
    violations: List[str]
    barrier_free_index: float

class OptimizationResult(BaseModel):
    status: str
    scores: LayoutScore
    metrics: SpatialEfficiencyMetrics
    recommendations: List[OptimizationRecommendation]
    dead_space: DeadSpaceReport
    metadata: Dict[str, Any] = Field(default_factory=dict)
