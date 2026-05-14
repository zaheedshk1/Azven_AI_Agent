from pydantic import BaseModel, Field
from typing import List, Dict, Any
from src.planning.models.room_model import Room
from src.planning.models.zone_model import Zone
from src.planning.models.circulation_model import CirculationModel

class PlanningResult(BaseModel):
    project_id: str
    rooms: List[Room]
    zones: List[Zone]
    circulation: CirculationModel
    violations: List[Dict[str, Any]] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
    score: float = 0.0
    metadata: Dict[str, Any] = Field(default_factory=dict)
