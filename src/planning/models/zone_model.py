from pydantic import BaseModel, Field
from typing import List, Dict, Any
from src.planning.models.room_model import ZoneType

class Zone(BaseModel):
    zone_id: str
    type: ZoneType
    rooms: List[str] = Field(default_factory=list) # room_ids
    description: str = ""
    access_control: List[str] = Field(default_factory=list)
