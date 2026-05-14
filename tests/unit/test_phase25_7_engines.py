import pytest
from src.client_ai.emotional.engines.comfort_engine import ComfortIntelligenceEngine
from src.client_ai.emotional.engines.wellness_engine import WellnessPreferenceEngine
from src.client_ai.emotional.engines.style_mapper import EmotionalStyleMapper
from src.client_ai.emotional.models.emotional_models import MoodType

def test_comfort_evaluation():
    engine = ComfortIntelligenceEngine()
    spatial_data = {"area": 20, "furniture_count": 12, "bottlenecks": ["door_access"]}
    signals = engine.evaluate_comfort(spatial_data)
    assert any(s.category == "Visual" and s.score < 0.6 for s in signals)
    assert any(s.category == "Ergonomic" and s.score < 0.9 for s in signals)

def test_wellness_inference():
    engine = WellnessPreferenceEngine()
    client_input = "I need a stress-free home with lots of natural light and a space for meditation."
    wellness = engine.infer_wellness(client_input, {})
    assert "Natural Light" in wellness.priorities
    assert wellness.meditation_needs is True
    assert wellness.biophilic_intensity > 0.6

def test_style_mapping():
    mapper = EmotionalStyleMapper()
    rooms = ["Living Room", "Home Office"]
    zones = mapper.map_mood_to_zones(MoodType.LUXURIOUS, rooms)
    assert len(zones) == 2
    assert zones[0].target_mood == MoodType.LUXURIOUS
    assert zones[1].target_mood == MoodType.PRODUCTIVE # Office override
