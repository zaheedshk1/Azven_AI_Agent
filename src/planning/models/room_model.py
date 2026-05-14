from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from enum import Enum

class ZoneType(str, Enum):
    PUBLIC = "PUBLIC"
    SEMI_PUBLIC = "SEMI_PUBLIC"
    PRIVATE = "PRIVATE"
    SERVICE = "SERVICE"
    EMERGENCY = "EMERGENCY"

class Room(BaseModel):
    room_id: str
    name: str
    room_type: str
    zone: Optional[ZoneType] = None
    area: Optional[float] = None # sqm
    adjacencies: List[str] = Field(default_factory=list) # List of room_ids
    requirements: Dict[str, Any] = Field(default_factory=dict)
    privacy_level: int = 1 # 1: Public, 5: High Private
    noise_level: str = "LOW" # LOW, MEDIUM, HIGH
