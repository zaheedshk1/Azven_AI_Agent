import pytest
from src.client_ai.emotional.engines.mood_engine import MoodInterpretationEngine
from src.client_ai.emotional.models.emotional_models import MoodType

def test_mood_inference():
    engine = MoodInterpretationEngine()
    client_input = "I want a peaceful and serene environment with a premium feel."
    preferences = {"lifestyle": ["Luxury Lifestyle"]}
    
    intent = engine.infer_intent(client_input, preferences)
    assert intent.dominant_mood == MoodType.CALM or intent.dominant_mood == MoodType.LUXURIOUS
    assert intent.confidence > 0.5

def test_mood_contradiction():
    engine = MoodInterpretationEngine()
    from src.client_ai.emotional.models.emotional_models import EmotionalIntent
    intent = EmotionalIntent(
        dominant_mood=MoodType.SOCIAL,
        secondary_moods=[MoodType.PRIVATE],
        intent_logic=[],
        confidence=0.8
    )
    conflicts = engine.detect_contradictions(intent)
    assert len(conflicts) > 0
    assert "contradiction" in conflicts[0]
