import pytest
from src.interior_ai.boq.wastage_engine import WastageEngine

def test_wastage_factors():
    engine = WastageEngine()
    assert engine.get_wastage_factor("Italian Marble") == 1.15
    assert engine.get_wastage_factor("Vitrified Tile") == 1.08
    assert engine.get_wastage_factor("Plywood") == 1.12
    assert engine.get_wastage_factor("Unknown") == 1.10
