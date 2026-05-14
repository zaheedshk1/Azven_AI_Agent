from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Tuple

class GeometryWarning(BaseModel):
    warning_type: str # e.g., "NARROW_SPACE", "INVALID_CLOSURE", "COMPLEX_SHAPE"
    message: str
    impact: str
    severity: str # LOW, MEDIUM, HIGH

class RoomGeometry(BaseModel):
    room_id: str
    points: List[Tuple[float, float]] # (x, y) coordinates in mm
    is_closed: bool
    area_sqm: float
    perimeter_m: float
    aspect_ratio: float
    is_convex: bool

class BoundaryResult(BaseModel):
    room_id: str
    boundary_type: str # LOOP, OPEN, INVALID
    wall_segments: int
    shared_boundaries: List[str] # IDs of adjacent rooms

class PolygonAnalysis(BaseModel):
    complexity_score: float # Ratio of actual perimeter to convex hull perimeter
    concave_points: int
    min_width_mm: float
    max_width_mm: float

class AdjacencyResult(BaseModel):
    room_id: str
    adjacent_rooms: List[str]
    connection_type: str # SHARED_WALL, DOOR, OPENING

class SpatialRelationship(BaseModel):
    room_a: str
    room_b: str
    relationship: str # ADJACENT, CONTAINED, OVERLAP
    shared_length_mm: float

class GeometryResult(BaseModel):
    status: str
    score: float # Geometric efficiency/regularity
    room_data: List[RoomGeometry]
    topology: List[SpatialRelationship]
    warnings: List[GeometryWarning]
    metadata: Dict[str, Any] = Field(default_factory=dict)
