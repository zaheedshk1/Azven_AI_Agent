from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class RoomLayout(BaseModel):
    room_id: str
    name: str
    type: str
    has_exterior_wall: bool = False
    has_window: bool = False
    adjacencies: List[str] = Field(default_factory=list)
    area: float = 0.0 # sqm
    is_internal: bool = False

class LayoutModel(BaseModel):
    project_id: str
    rooms: List[RoomLayout]
    circulation_area: float = 0.0
    total_area: float = 0.0
    metadata: Dict[str, Any] = Field(default_factory=dict)
