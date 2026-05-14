from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class RoomVolumeMetrics(BaseModel):
    room_id: str
    floor_area_sqm: float
    height_m: float
    total_volume_cum: float
    usable_volume_cum: float
    volumetric_efficiency: float

class HeightProfile(BaseModel):
    element_id: str
    base_elevation_m: float
    ceiling_height_m: float
    top_elevation_m: float
    clearance_m: float

class VerticalConnection(BaseModel):
    connection_id: str
    from_floor: int
    to_floor: int
    type: str # STAIR, ELEVATOR, RAMP
    status: str # CONNECTED, BROKEN, PARTIAL
    capacity_load: float

class StaircaseContinuity(BaseModel):
    stair_id: str
    start_floor: int
    end_floor: int
    headroom_clearance_m: float
    is_continuous: bool
    warnings: List[str] = Field(default_factory=list)

class ClearanceReport(BaseModel):
    element_id: str
    type: str # HEADROOM, BEAM, CEILING
    required_m: float
    actual_m: float
    status: str # PASS, FAIL
    safety_risk: str # LOW, MEDIUM, HIGH, CRITICAL

class FloorStackModel(BaseModel):
    floor_index: int
    elevation_m: float
    height_m: float
    aligned_rooms: List[str] = Field(default_factory=list)
    misaligned_wet_areas: List[str] = Field(default_factory=list)

class VolumeAnalysis(BaseModel):
    total_building_volume_cum: float
    room_metrics: List[RoomVolumeMetrics]
    volumetric_utilization_ratio: float

class SpatialProjectionResult(BaseModel):
    element_id: str
    symbolic_volume_type: str # BOX, CYLINDER, IRREGULAR
    dimensions_m: Dict[str, float]

class Spatial3DResult(BaseModel):
    status: str
    volume_analysis: VolumeAnalysis
    height_profiles: List[HeightProfile]
    vertical_connections: List[VerticalConnection]
    staircase_continuity: List[StaircaseContinuity]
    clearance_reports: List[ClearanceReport]
    floor_stacks: List[FloorStackModel]
    metadata: Dict[str, Any] = Field(default_factory=list)
