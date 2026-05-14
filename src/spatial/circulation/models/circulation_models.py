from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class TravelDistanceResult(BaseModel):
    path_id: str
    from_node: str
    to_node: str
    distance_mm: float
    is_compliant: bool
    limit_mm: Optional[float] = None

class PathAnalysis(BaseModel):
    nodes: List[str]
    total_distance_mm: float
    continuity: bool
    is_redundant: bool
    dead_end_detected: bool

class AccessibilityResult(BaseModel):
    is_accessible: bool
    route_interrupted_by: List[str] # e.g., ["STAIRS", "STEP"]
    turning_radius_compliant: bool
    accessibility_score: float

class EvacuationResult(BaseModel):
    exit_reachability: bool
    max_travel_distance_mm: float
    dead_end_lengths: Dict[str, float]
    evacuation_score: float
    warnings: List[str]

class BottleneckWarning(BaseModel):
    location_node: str
    constriction_mm: float
    risk_level: str # LOW, MEDIUM, HIGH
    message: str

class FlowEfficiency(BaseModel):
    efficiency_score: float
    waste_ratio: float
    path_redundancy_ratio: float

class CirculationResult(BaseModel):
    status: str
    overall_score: float
    paths: List[PathAnalysis]
    accessibility: AccessibilityResult
    evacuation: EvacuationResult
    bottlenecks: List[BottleneckWarning]
    efficiency: FlowEfficiency
    metadata: Dict[str, Any] = Field(default_factory=dict)
