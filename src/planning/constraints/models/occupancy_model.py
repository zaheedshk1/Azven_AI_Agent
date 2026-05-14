from pydantic import BaseModel, Field
from typing import List, Dict, Any

class OccupancyData(BaseModel):
    room_id: str
    room_type: str
    area: float # sqm
    occupant_load_factor: float # area per person
    calculated_load: int = 0
    exit_capacity: int = 0 # persons per min
    is_safe: bool = True

class OccupancyResult(BaseModel):
    total_load: int
    total_exit_capacity: int
    room_details: List[OccupancyData]
    violations: List[str] = Field(default_factory=list)
