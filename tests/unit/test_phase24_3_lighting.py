import pytest
from src.interior_ai.styles.lighting_styles import LightingStyleEngine

def test_lighting_recommendation_luxury_living():
    engine = LightingStyleEngine()
    rec = engine.get_room_lighting_recommendation("LIVING_ROOM", "LUXURY")
    assert "Layered Lighting" in rec["lighting_types"]
    assert "Central Chandelier" in rec["lighting_types"]
    assert rec["mood"] == "Sophisticated & Warm"

def test_lighting_recommendation_industrial_kitchen():
    engine = LightingStyleEngine()
    rec = engine.get_room_lighting_recommendation("KITCHEN", "INDUSTRIAL")
    assert "Track Lights" in rec["lighting_types"]
    assert rec["mood"] == "Moody & Edgy"
