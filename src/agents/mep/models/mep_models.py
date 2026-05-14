from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class MEPResult(BaseModel):
    status: str
    score: float
    reasoning: List[str]
    recommendations: List[str]
    metadata: Dict[str, Any] = Field(default_factory=dict)

class HVACAnalysis(BaseModel):
    continuity: bool
    zones_covered: List[str]
    dead_zones: List[str]
    conflicts: List[str]

class PlumbingAnalysis(BaseModel):
    stack_integrity: bool
    shaft_alignment: bool
    wet_area_conflicts: List[str]
    drainage_status: str

class ElectricalAnalysis(BaseModel):
    accessibility: bool
    path_efficiency: float
    emergency_routing: bool
    service_conflicts: List[str]

class ShaftConflict(BaseModel):
    shaft_id: str
    conflict_type: str
    involved_services: List[str]
    severity: str

class ServiceClash(BaseModel):
    service_a: str
    service_b: str
    location_tag: str
    clash_type: str # e.g., "HARD", "SOFT", "ACCESS"
