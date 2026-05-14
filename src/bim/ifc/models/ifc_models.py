from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class IFCEntity(BaseModel):
    global_id: str
    ifc_type: str # e.g., "IfcWall", "IfcDoor"
    name: Optional[str] = None
    properties: Dict[str, Any] = Field(default_factory=dict)
    location: Optional[Dict[str, float]] = None # Symbolic coords

class IFCWall(IFCEntity):
    thickness_mm: Optional[float] = None
    height_m: Optional[float] = None

class IFCDoor(IFCEntity):
    width_mm: Optional[float] = None
    height_mm: Optional[float] = None
    is_external: bool = False

class IFCWindow(IFCEntity):
    width_mm: Optional[float] = None
    height_mm: Optional[float] = None

class IFCSlab(IFCEntity):
    thickness_mm: Optional[float] = None
    level: str

class IFCSpace(IFCEntity):
    area_sqm: float
    volume_cum: Optional[float] = None
    floor_number: int

class IFCStair(IFCEntity):
    start_level: str
    end_level: str
    step_count: Optional[int] = None

class IFCColumn(IFCEntity):
    profile: str
    material: str

class IFCBeam(IFCEntity):
    span_m: float

class IFCRelationship(BaseModel):
    rel_type: str # e.g., "CONTAINS", "BOUNDS", "CONNECTS"
    relating_id: str
    related_id: str
    metadata: Dict[str, Any] = Field(default_factory=dict)

class BIMSemanticNode(BaseModel):
    node_id: str
    semantic_type: str # e.g., "ACCESS_POINT", "ENCLOSURE", "VERTICAL_TRANSITION"
    entity_ref: str
    tags: List[str] = Field(default_factory=list)

class BIMGraph(BaseModel):
    nodes: List[BIMSemanticNode]
    edges: List[IFCRelationship]

class IFCProject(BaseModel):
    project_id: str
    site_name: str
    levels: List[str]
    entities: List[IFCEntity]
    relationships: List[IFCRelationship]

class IFCParseResult(BaseModel):
    status: str
    entities_count: int
    relationships_count: int
    levels_detected: List[str]
    graph: BIMGraph
    warnings: List[str] = Field(default_factory=list)
