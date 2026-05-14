from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class BIMClash(BaseModel):
    clash_id: str
    type: str # e.g., "HARD_CLASH", "CLEARANCE_CLASH", "FUNCTIONAL_CLASH"
    elements: List[str] # List of conflicting Global IDs
    systems: List[str] # e.g., ["HVAC", "STRUCTURAL"]
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    description: str
    recommendation: str

class BIMSystemConflict(BaseModel):
    conflict_id: str
    involved_systems: List[str]
    violation_type: str
    impact: str
    priority: str

class BIMClearanceViolation(BaseModel):
    element_id: str
    required_clearance_mm: float
    actual_clearance_mm: float
    message: str

class BIMVerticalRoutingResult(BaseModel):
    routing_id: str
    system: str
    status: str # ALIGNED, MISALIGNED, DISCONNECTED
    levels: List[int]
    warnings: List[str] = Field(default_factory=list)

class BIMCoordinationTrace(BaseModel):
    step: str
    logic: str
    result: str

class BIMCoordinationRecommendation(BaseModel):
    recommendation_id: str
    type: str # REROUTE, RELOCATE, RESIZE
    description: str
    impact_on_other_systems: str
    priority: str

class BIMMEPConflict(BaseModel):
    mep_system_a: str
    mep_system_b: str
    clash_type: str
    location_summary: str

class BIMAccessibilityConflict(BaseModel):
    element_id: str
    barrier_type: str
    accessibility_impact: str

class BIMCoordinationResult(BaseModel):
    status: str
    clashes: List[BIMClash] = Field(default_factory=list)
    system_conflicts: List[BIMSystemConflict] = Field(default_factory=list)
    vertical_routing: List[BIMVerticalRoutingResult] = Field(default_factory=list)
    recommendations: List[BIMCoordinationRecommendation] = Field(default_factory=list)
    traces: List[BIMCoordinationTrace] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class BIMCoordinationRequest(BaseModel):
    project_id: str
    ifc_data: Dict[str, Any]
    systems_to_check: List[str] = Field(default_factory=list)
