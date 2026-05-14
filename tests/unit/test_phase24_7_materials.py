import pytest
from src.interior_ai.boq.material_quantity_engine import MaterialQuantityEngine

def test_material_sheet_calculations():
    engine = MaterialQuantityEngine()
    # 320 sqft should be ~10 sheets + 10% wastage = 11 sheets
    q = engine.calculate_laminate_sheets(320)
    assert q.calculated_quantity >= 11
    assert q.unit == "nos"

def test_edge_banding_rolls():
    engine = MaterialQuantityEngine()
    # 328 rft is one roll
    q = engine.calculate_edge_banding_rolls(328)
    assert q.calculated_quantity >= 2 # 1 roll + wastage + ceil
