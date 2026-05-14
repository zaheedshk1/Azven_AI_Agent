from typing import Dict, Any, List
from ..models.emotional_models import (
    EmotionalAnalysisResponse, EmotionalProfile, EmotionalIntent,
    WellnessPreference, ComfortSignal, EmotionalZone, SpatialPsychologyRule
)
from ..engines.mood_engine import MoodInterpretationEngine
from ..engines.comfort_engine import ComfortIntelligenceEngine
from ..engines.wellness_engine import WellnessPreferenceEngine
from ..engines.style_mapper import EmotionalStyleMapper
from ..engines.lighting_engine import LightingEmotionEngine
from ..engines.psychology_engine import SpatialPsychologyEngine
from ..engines.conflict_engine import EmotionalConflictEngine
from ..traces.trace_engine import EmotionalReasoningTraceEngine

class EmotionalService:
    def __init__(self):
        self.mood_engine = MoodInterpretationEngine()
        self.comfort_engine = ComfortIntelligenceEngine()
        self.wellness_engine = WellnessPreferenceEngine()
        self.style_mapper = EmotionalStyleMapper()
        self.lighting_engine = LightingEmotionEngine()
        self.psychology_engine = SpatialPsychologyEngine()
        self.conflict_engine = EmotionalConflictEngine()
        self.trace_engine = EmotionalReasoningTraceEngine()

    def analyze_emotional_intent(self, client_data: Dict[str, Any], spatial_data: Dict[str, Any]) -> EmotionalAnalysisResponse:
        # 1. Infer Mood Intent
        client_input = client_data.get("description", "")
        preferences = client_data.get("preferences", {})
        intent = self.mood_engine.infer_intent(client_input, preferences)
        
        # 2. Evaluate Comfort
        comfort_signals = self.comfort_engine.evaluate_comfort(spatial_data)
        
        # 3. Infer Wellness
        health_data = client_data.get("health", {})
        wellness = self.wellness_engine.infer_wellness(client_input, health_data)
        
        # 4. Map Style to Zones
        rooms = spatial_data.get("rooms", ["Living Room", "Master Bedroom", "Home Office"])
        zones = self.style_mapper.map_mood_to_zones(intent.dominant_mood, rooms)
        
        # 5. Suggest Lighting
        lighting = self.lighting_engine.suggest_lighting(intent.dominant_mood)
        
        # 6. Analyze Psychology
        psychology_report = self.psychology_engine.analyze_perception(spatial_data)
        
        # 7. Detect Conflicts
        constraints = {
            "budget_tier": client_data.get("budget_tier", "MID_RANGE"),
            "open_layout": spatial_data.get("open_layout", False)
        }
        conflicts = self.conflict_engine.detect_conflicts(intent, constraints)
        
        # 8. Profile
        profile = EmotionalProfile(
            client_id=client_data.get("client_id", "unknown"),
            primary_intent=intent,
            wellness=wellness,
            comfort_expectations=comfort_signals,
            zonal_goals=zones
        )
        
        # 9. Trace
        logic = intent.intent_logic + wellness.priorities + [f"Applied {len(psychology_report)} psychology rules."]
        mapping = {room.room_name: room.target_mood.value for room in zones}
        trace = self.trace_engine.generate_trace(
            logic=logic,
            mapping=mapping,
            psychology=[r.principle for r in psychology_report],
            confidence=intent.confidence
        )
        
        return EmotionalAnalysisResponse(
            profile=profile,
            psychology_report=psychology_report,
            lighting_suggestions=lighting,
            conflicts=conflicts,
            trace=trace
        )
