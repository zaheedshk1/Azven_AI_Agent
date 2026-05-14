from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class SpatialConflict(BaseModel):
    conflict_id: str
    type: str # e.g., "OVERLAP", "OBSTRUCTION", "ZONING"
    involved_elements: List[str]
    description: Optional[str] = None
    severity: str # LOW, MEDIUM, HIGH, CRITICAL

class ClearanceViolation(BaseModel):
    element_id: str
    required_clearance_mm: float
    actual_clearance_mm: float
    message: Optional[str] = None

class ZoningConflict(BaseModel):
    zone_a: str
    zone_b: str
    violation_type: str # e.g., "ADJACENCY_VIOLATION"
    impact: str

class AccessibilityConflict(BaseModel):
    route_id: str
    violation: str # e.g., "TURNING_RADIUS", "STEP_DETECTED"
    impact: str

class ConstraintResolution(BaseModel):
    conflict_id: str
    recommendation: str
    action: str # e.g., "SHIFT", "RESIZE", "BUFFER"
    parameters: Dict[str, Any] = Field(default_factory=dict)
    priority: str

class SpatialOptimizationHint(BaseModel):
    target_area: str
    hint: str
    impact: str

class ConstraintResult(BaseModel):
    status: str
    conflicts: List[SpatialConflict]
    clearance_violations: List[ClearanceViolation]
    zoning_conflicts: List[ZoningConflict]
    accessibility_conflicts: List[AccessibilityConflict]
    resolutions: List[ConstraintResolution]
    metadata: Dict[str, Any] = Field(default_factory=dict)
