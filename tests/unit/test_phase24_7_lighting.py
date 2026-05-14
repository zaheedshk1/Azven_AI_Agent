import pytest
from src.interior_ai.boq.lighting_quantity_engine import LightingQuantityEngine

def test_lighting_boq_estimation():
    engine = LightingQuantityEngine()
    q = engine.estimate_lighting_boq(200.0, 60.0)
    
    assert len(q) == 3
    spots = next(m for m in q if m.item_id == "spotlights_nos")
    assert spots.calculated_quantity >= 8 # 200/25
    
    strips = next(m for m in q if m.item_id == "led_strip_rft")
    assert strips.calculated_quantity == 66.0 # 60 * 1.1
