from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..models.boq_models import BudgetTier
from ..ontology.style_types import InteriorStyle

class MoodboardDefinition(BaseModel):
    title: str
    style_direction: str
    primary_palette: List[str]
    accent_palette: List[str]
    material_tags: List[str]
    lighting_mood: str
    furniture_language: str
    atmosphere: str

class MaterialPairing(BaseModel):
    material_a: str
    material_b: str
    harmony_score: float
    luxury_level: str
    compatibility_reasoning: str

class LightingScene(BaseModel):
    scene_name: str
    ambient_intensity: str # Low, Medium, High
    accent_focus: List[str]
    cove_usage: bool
    mood_description: str

class RenderGuidance(BaseModel):
    suggested_camera_views: List[Dict[str, Any]] # position, target, focal_length
    focal_elements: List[str]
    lighting_highlights: List[str]
    storytelling_sequence: List[str]

class LuxuryDesignReport(BaseModel):
    overall_luxury_tier: str # LOW, GOOD, PREMIUM, ULTRA_LUXURY
    visual_balance_score: float
    material_sophistication: float
    lighting_richness: float
    spatial_openness: float
    findings: List[str]

class ClientStory(BaseModel):
    narrative_points: List[str]
    design_intent: str
    key_value_propositions: List[str]

class PresentationSummary(BaseModel):
    project_id: str
    room_summaries: List[Dict[str, Any]]
    style_overview: Dict[str, Any]
    material_palette: List[str]
    luxury_insights: List[str]
    timestamp: datetime = Field(default_factory=datetime.now)

class PresentationTrace(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    operation: str
    logic_steps: List[str]
    impact_score: float = 0.0
    timestamp: datetime = Field(default_factory=datetime.now)
