from pydantic import BaseModel, Field
from typing import List, Dict, Any

class Path(BaseModel):
    path_id: str
    nodes: List[str] # Sequential room_ids
    type: str # PRIMARY, SECONDARY, EMERGENCY
    distance: float = 0.0
    is_blocked: bool = False

class CirculationModel(BaseModel):
    paths: List[Path] = Field(default_factory=list)
    accessibility_score: float = 1.0
    bottlenecks: List[str] = Field(default_factory=list)
