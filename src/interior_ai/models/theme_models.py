from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from .style_models import StyleDefinition
from .material_models import MaterialDefinition

class ColorHarmony(BaseModel):
    base_color: str
    colors: List[str]
    is_balanced: bool
    harmony_type: str # MONOCHROMATIC, ANALOGOUS, COMPLEMENTARY, etc.
    score: float = 1.0

class ThemeDefinition(BaseModel):
    theme_id: str
    name: str
    primary_style: str
    color_palette: List[str]
    material_hierarchy: List[str]
    lighting_mood: str
    luxury_heuristics: List[str] = Field(default_factory=list)

class ThemeValidationReport(BaseModel):
    is_consistent: bool
    consistency_score: float
    violations: List[str] = Field(default_factory=list)
    suggestions: List[str] = Field(default_factory=list)
    trace: Optional[Dict[str, Any]] = None
