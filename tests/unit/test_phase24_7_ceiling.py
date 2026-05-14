import pytest
from src.interior_ai.boq.ceiling_quantity_engine import CeilingQuantityEngine

def test_ceiling_boq_estimation():
    engine = CeilingQuantityEngine()
    q = engine.estimate_ceiling_boq(100.0, 40.0)
    
    assert len(q) >= 3
    gyp = next(m for m in q if m.item_id == "gypsum_board_area")
    assert gyp.calculated_quantity == pytest.approx(110.0) # 100 * 1.10
    assert any(m.item_id == "cove_patti_rft" for m in q)
