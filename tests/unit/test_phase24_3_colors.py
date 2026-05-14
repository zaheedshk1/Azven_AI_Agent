import pytest
from src.interior_ai.styles.color_theory import ColorTheoryEngine

def test_color_harmony_monochromatic():
    engine = ColorTheoryEngine()
    harmony = engine.check_harmony(["#FFFFFF"])
    assert harmony.is_balanced is True
    assert harmony.harmony_type == "MONOCHROMATIC"

def test_color_harmony_luxury_pair():
    engine = ColorTheoryEngine()
    harmony = engine.check_harmony(["#FFFFFF", "#D4AF37"]) # White + Gold
    assert harmony.is_balanced is True
    assert harmony.harmony_type == "LUXURY_PAIR"

def test_color_conflict_neon():
    engine = ColorTheoryEngine()
    harmony = engine.check_harmony(["#00FF00", "#FF00FF"])
    assert harmony.is_balanced is False
    assert harmony.score < 0.5
