from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class MaterialProperties(BaseModel):
    durability: int = 5 # 1-10
    maintenance: int = 5 # 1-10
    cost_index: int = 5 # 1-10
    texture: str
    reflectivity: float = 0.0 # 0.0 to 1.0

class MaterialDefinition(BaseModel):
    material_id: str
    name: str
    category: str # FLOORING, WALL_FINISH, CEILING, FURNITURE
    properties: MaterialProperties
    compatible_styles: List[str]
    tags: List[str] = Field(default_factory=list)

class MaterialRecommendation(BaseModel):
    area_type: str
    suggested_material: str
    reasoning: str
    alternatives: List[str] = Field(default_factory=list)
