import pytest
from src.interior_ai.styles.ceiling_styles import CeilingStyleEngine

def test_ceiling_recommendation_luxury_bedroom():
    engine = CeilingStyleEngine()
    rec = engine.get_ceiling_recommendation("BEDROOM", "LUXURY")
    assert any("Cove Ceiling" in t for t in rec["ceiling_types"])
    assert "Maximize central height" in rec["height_optimization"]

def test_ceiling_recommendation_industrial_living():
    engine = CeilingStyleEngine()
    rec = engine.get_ceiling_recommendation("LIVING_ROOM", "INDUSTRIAL")
    assert "Exposed Concrete Finish" in rec["ceiling_types"]
    assert "Zero drop" in rec["height_optimization"]
