import pytest
from src.interior_ai.boq.paint_estimation_engine import PaintEstimationEngine

def test_paint_boq_estimation():
    engine = PaintEstimationEngine()
    q = engine.estimate_paint_boq(650) # 10 liters approx
    
    assert len(q) == 3
    paint = next(m for m in q if m.item_id == "finish_paint_liters")
    assert 10.5 <= paint.calculated_quantity <= 11.5 # 650/65 * 1.1 = 11.0
