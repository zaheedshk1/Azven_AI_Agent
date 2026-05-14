import pytest
from src.interior_ai.boq.furniture_quantity_engine import FurnitureQuantityEngine

def test_wardrobe_quantity_estimation():
    engine = FurnitureQuantityEngine()
    # 4ft x 7ft wardrobe in mm
    dims = {"width": 1219.2, "height": 2133.6, "depth": 609.6}
    q = engine.estimate_item_quantities("WARDROBE", dims)
    
    assert len(q) > 0
    ply = next(m for m in q if m.item_id == "wardrobe_plywood")
    assert ply.calculated_quantity > 150 # front area 28 * 5.5 * 1.1

def test_bed_quantity_estimation():
    engine = FurnitureQuantityEngine()
    # King bed 6ft x 6.5ft
    dims = {"width": 1828.8, "height": 1981.2, "depth": 457.2}
    q = engine.estimate_item_quantities("BED", dims)
    
    assert len(q) > 0
    assert any(m.item_id == "bed_plywood" for m in q)
