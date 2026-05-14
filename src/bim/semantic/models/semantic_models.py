from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class SemanticClassification(BaseModel):
    category: str # e.g., "CIRCULATION", "ENCLOSURE", "STRUCTURAL", "OPENING"
    sub_category: str # e.g., "LOAD_BEARING_WALL", "FACADE_WALL", "EMERGENCY_EXIT"
    confidence: float = 1.0

class SemanticWall(BaseModel):
    global_id: str
    classification: SemanticClassification
    is_external: bool = False
    is_load_bearing: bool = False
    bounded_spaces: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SemanticDoor(BaseModel):
    global_id: str
    classification: SemanticClassification
    is_emergency_exit: bool = False
    is_accessible: bool = True
    connected_spaces: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SemanticSpace(BaseModel):
    global_id: str
    function: str # e.g., "BEDROOM", "KITCHEN", "CORRIDOR"
    zone: str # e.g., "PRIVATE", "PUBLIC", "SERVICE"
    area_sqm: float
    connectivity_depth: int = 0
    is_accessible: bool = True
    natural_light_access: bool = False
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SemanticZone(BaseModel):
    zone_id: str
    type: str # e.g., "PRIVATE", "PUBLIC", "SERVICE", "VERTICAL_CORE"
    spaces: List[str] = Field(default_factory=list)
    access_hierarchy: int = 0

class SemanticCirculation(BaseModel):
    path_id: str
    type: str # e.g., "HORIZONTAL", "VERTICAL", "EMERGENCY"
    elements: List[str] = Field(default_factory=list)
    is_continuous: bool = True
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SemanticVerticalCore(BaseModel):
    core_id: str
    elements: List[str] = Field(default_factory=list) # stairs, lifts
    floors_served: List[int] = Field(default_factory=list)

class SemanticStructuralElement(BaseModel):
    global_id: str
    type: str # e.g., "COLUMN", "BEAM", "SLAB"
    load_bearing_role: str # e.g., "PRIMARY_SUPPORT", "LATERAL_STABILITY"

class SemanticRelationship(BaseModel):
    type: str # e.g., "ROOM_CONNECTED_TO_CORRIDOR", "STAIR_SERVES_FLOOR"
    source_id: str
    target_id: str
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SemanticInterpretationResult(BaseModel):
    status: str
    walls: List[SemanticWall] = Field(default_factory=list)
    doors: List[SemanticDoor] = Field(default_factory=list)
    spaces: List[SemanticSpace] = Field(default_factory=list)
    zones: List[SemanticZone] = Field(default_factory=list)
    circulation_paths: List[SemanticCirculation] = Field(default_factory=list)
    relationships: List[SemanticRelationship] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)
