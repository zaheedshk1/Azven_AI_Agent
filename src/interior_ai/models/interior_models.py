from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..ontology.room_types import RoomType, RoomFunction
from ..ontology.furniture_types import FurnitureType
from ..ontology.activity_types import ActivityType
from ..ontology.style_types import InteriorStyle

class InteriorElement(BaseModel):
    element_id: str
    element_type: str # FURNITURE, DECOR, EQUIPMENT
    category: str
    geometry: Dict[str, Any]
    metadata: Dict[str, Any] = Field(default_factory=dict)

class FurnitureLayout(BaseModel):
    room_id: str
    items: List[InteriorElement]
    style: InteriorStyle = InteriorStyle.MODERN

class RoomActivity(BaseModel):
    activity_type: ActivityType
    description: str
    required_space_sqm: float
    furniture_involved: List[str] # element_ids

class InteriorRoomState(BaseModel):
    room_id: str
    room_type: RoomType
    functions: List[RoomFunction]
    activities: List[RoomActivity]
    layout: FurnitureLayout
    is_private: bool
    area_sqm: float
    proportions: Dict[str, float] # length, width, ratio
    adjacencies: List[str] # room_ids
    metadata: Dict[str, Any] = Field(default_factory=dict)
