from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class MoodType(str, Enum):
    CALM = "CALM"
    COZY = "COZY"
    LUXURIOUS = "LUXURIOUS"
    PRODUCTIVE = "PRODUCTIVE"
    ENERGETIC = "ENERGETIC"
    MINIMAL = "MINIMAL"
    WELLNESS = "WELLNESS"
    SOCIAL = "SOCIAL"
    PRIVATE = "PRIVATE"
    MEDITATIVE = "MEDITATIVE"

class EmotionalIntent(BaseModel):
    dominant_mood: MoodType
    secondary_moods: List[MoodType] = Field(default_factory=list)
    intent_logic: List[str]
    confidence: float

class WellnessPreference(BaseModel):
    priorities: List[str] # e.g., "Natural Light", "Acoustics", "Biophilia"
    biophilic_intensity: float # 0 to 1
    sleep_quality_focus: bool
    meditation_needs: bool
    stress_reduction_priority: float # 0 to 1

class ComfortSignal(BaseModel):
    category: str # "Thermal", "Visual", "Acoustic", "Ergonomic"
    score: float # 0 to 1
    triggers: List[str]
    optimizations: List[str]

class EmotionalZone(BaseModel):
    room_name: str
    target_mood: MoodType
    lighting_intent: str
    material_vibe: str
    spatial_proportion_goal: str

class LightingEmotionProfile(BaseModel):
    mode: str # "Relaxation", "Productivity", "Hospitality", "Circadian"
    color_temp_k: int
    intensity_level: float # 0 to 1
    layering_strategy: List[str]
    emotional_impact: str

class EmotionalProfile(BaseModel):
    client_id: str
    primary_intent: EmotionalIntent
    wellness: WellnessPreference
    comfort_expectations: List[ComfortSignal]
    zonal_goals: List[EmotionalZone]
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SpatialPsychologyRule(BaseModel):
    id: str
    principle: str
    observation: str
    impact_score: float # -1 to 1 (negative is stress-inducing)
    mitigation: Optional[str] = None

class EmotionalReasoningTrace(BaseModel):
    logic_chain: List[str]
    emotional_mapping: Dict[str, str]
    psychology_applied: List[str]
    confidence: float
    timestamp: str

class EmotionalAnalysisResponse(BaseModel):
    profile: EmotionalProfile
    psychology_report: List[SpatialPsychologyRule]
    lighting_suggestions: List[LightingEmotionProfile]
    conflicts: List[Dict[str, Any]]
    trace: EmotionalReasoningTrace
