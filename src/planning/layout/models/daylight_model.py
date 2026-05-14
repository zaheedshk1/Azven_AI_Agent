from pydantic import BaseModel, Field
from typing import List, Dict, Any

class DaylightModel(BaseModel):
    lit_rooms_ratio: float
    dark_rooms: List[str] = Field(default_factory=list)
    exterior_access_score: float
    score: float
    reasoning: List[str] = Field(default_factory=list)

class VentilationModel(BaseModel):
    cross_ventilation_potential: float
    isolated_pockets: List[str] = Field(default_factory=list)
    ventilated_toilets_ratio: float
    score: float
    recommendations: List[str] = Field(default_factory=list)
