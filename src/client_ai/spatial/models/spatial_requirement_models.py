from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class SpatialZoneType(str, Enum):
    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"
    SEMI_PRIVATE = "SEMI_PRIVATE"
    SERVICE = "SERVICE"
    SOCIAL = "SOCIAL"
    QUIET = "QUIET"
    WORK = "WORK"

class AdjacencyStrength(str, Enum):
    MANDATORY = "MANDATORY"
    PREFERRED = "PREFERRED"
    NEUTRAL = "NEUTRAL"
    AVOID = "AVOID"

class RoomSpatialRequirement(BaseModel):
    room_type: str
    min_area_sqm: float
    recommended_area_sqm: float
    zone: SpatialZoneType
    priority: str # HIGH, MEDIUM, LOW
    reasoning: List[str] = Field(default_factory=list)

class RoomAdjacency(BaseModel):
    room_a: str
    room_b: str
    strength: AdjacencyStrength
    reason: str

class SpatialZoningPlan(BaseModel):
    zones: Dict[SpatialZoneType, List[str]]
    hierarchy: List[SpatialZoneType]
    separation_requirements: List[Dict[str, Any]]

class CirculationPreference(BaseModel):
    type: str # DIRECT, LAYERED, FORMAL, SERVICE
    priority_routes: List[Dict[str, str]]
    accessibility_needs: List[str]

class SpatialReasoningTrace(BaseModel):
    id: str
    decision_type: str # SIZING, ADJACENCY, ZONING, CIRCULATION, WORKFLOW, TRANSITION
    logic: List[str]
    impacted_spaces: List[str]
    timestamp: str

class TransitionSpaceRequirement(BaseModel):
    type: str # CORRIDOR, FOYER, LOBBY, VESTIBULE
    connecting_zones: List[SpatialZoneType]
    min_width_m: float
    recommended_width_m: float
    reason: str

class WorkflowPlan(BaseModel):
    name: str # KITCHEN_TRIANGLE, WORK_POD, GUEST_FLOW
    rooms: List[str]
    description: str
    efficiency_target: str # HIGH, MEDIUM
