import pytest
from src.interior_ai.visualization.material_palette_engine import MaterialPaletteEngine

def test_material_pairings():
    engine = MaterialPaletteEngine()
    pairings = engine.evaluate_pairings(["Italian Marble", "Walnut Veneer", "Brass"])
    assert len(pairings) > 0
    assert any(p.luxury_level == "PREMIUM" for p in pairings)
    assert any("warmth" in p.compatibility_reasoning.lower() for p in pairings)

def test_suggested_palette():
    engine = MaterialPaletteEngine()
    palette = engine.get_suggested_palette("LUXURY")
    assert "Marble" in palette[0]
