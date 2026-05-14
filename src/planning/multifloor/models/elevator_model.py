from pydantic import BaseModel, Field
from typing import List, Dict, Any

class Elevator(BaseModel):
    id: str
    capacity_persons: int
    speed_ms: float = 1.0
    floors_served: List[int]
    type: str = "PASSENGER" # PASSENGER, SERVICE, FIRE

class ElevatorModel(BaseModel):
    elevators: List[Elevator]
    total_capacity: int
    adequacy_ratio: float # Capacity / Required
    is_adequate: bool
    violations: List[str] = Field(default_factory=list)
