from pydantic import BaseModel, Field
from typing import List, Dict, Any

class VentilationModel(BaseModel):
    cross_ventilation_potential: float
    isolated_pockets: List[str] = Field(default_factory=list)
    ventilated_toilets_ratio: float
    score: float
    recommendations: List[str] = Field(default_factory=list)
