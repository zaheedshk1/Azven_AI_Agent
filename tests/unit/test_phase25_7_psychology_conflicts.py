import pytest
from src.client_ai.emotional.engines.lighting_engine import LightingEmotionEngine
from src.client_ai.emotional.engines.psychology_engine import SpatialPsychologyEngine
from src.client_ai.emotional.engines.conflict_engine import EmotionalConflictEngine
from src.client_ai.emotional.models.emotional_models import MoodType, EmotionalIntent

def test_lighting_suggestions():
    engine = LightingEmotionEngine()
    suggestions = engine.suggest_lighting(MoodType.PRODUCTIVE)
    assert any(s.mode == "Productivity" and s.color_temp_k == 4000 for s in suggestions)
    assert any(s.mode == "Circadian" for s in suggestions)

def test_psychology_analysis():
    engine = SpatialPsychologyEngine()
    spatial_data = {"min_corridor_width": 800, "furniture_density": 10, "has_focal_point": True}
    report = engine.analyze_perception(spatial_data)
    assert any(r.principle == "Spatial Anxiety" for r in report)
    assert any(r.principle == "Visual Anchor" for r in report)

def test_emotional_conflicts():
    engine = EmotionalConflictEngine()
    intent = EmotionalIntent(dominant_mood=MoodType.LUXURIOUS, intent_logic=[], confidence=0.9)
    constraints = {"budget_tier": "ECONOMY", "open_layout": True}
    conflicts = engine.detect_conflicts(intent, constraints)
    assert any("Financial-Emotional Mismatch" in c["category"] for c in conflicts)
