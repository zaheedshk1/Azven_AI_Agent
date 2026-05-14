from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..ontology.style_types import InteriorStyle

class StyleCharacteristic(BaseModel):
    name: str
    description: str
    impact_weight: float = 1.0 # 0.0 to 1.0

class StyleDefinition(BaseModel):
    style: InteriorStyle
    name: str
    description: str
    key_characteristics: List[StyleCharacteristic]
    primary_palette: List[str] # Hex codes or names
    accent_palette: List[str]
    preferred_materials: List[str]
    lighting_preference: str
    furniture_language: str
    luxury_score: float = 0.5 # 0.0 to 1.0

class StyleAnalysisResult(BaseModel):
    style_id: str
    match_score: float
    detected_characteristics: List[str]
    conflicts: List[str]
    recommendations: List[str]

class StyleTrace(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    operation: str
    style_context: Optional[InteriorStyle] = None
    logic_steps: List[str]
    impact_score: float = 0.0
    timestamp: datetime = Field(default_factory=datetime.now)
