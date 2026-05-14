from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class RoomRef(BaseModel):
    room_id: str = Field(default_factory=lambda: "R-UNKNOWN")
    type: str
    occupancy: int = 0

class Floor(BaseModel):
    floor_id: str = Field(default_factory=lambda: "F-UNKNOWN")
    level: int
    name: str = "Unnamed Floor"
    rooms: List[RoomRef] = Field(default_factory=list)
    zone_type: str = "MIXED" # PUBLIC, PRIVATE, SERVICE, etc.
    area: float = 0.0
    stair_ids: List[str] = Field(default_factory=list)
    elevator_ids: List[str] = Field(default_factory=list)

class TowerModel(BaseModel):
    tower_id: str = "T-UNKNOWN"
    floors: List[Floor]
    total_height: float = 0.0
    metadata: Dict[str, Any] = Field(default_factory=dict)
