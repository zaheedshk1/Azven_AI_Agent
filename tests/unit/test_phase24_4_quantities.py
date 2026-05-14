import pytest
from src.interior_ai.boq.quantity_estimator import QuantityEstimator

def test_estimate_wardrobe_quantities():
    estimator = QuantityEstimator()
    # 4ft wide, 7ft high wardrobe
    measurements = estimator.estimate_wardrobe_quantities(4.0, 7.0)
    
    assert len(measurements) == 3
    shutter_m = next(m for m in measurements if m.item_id == "wardrobe_shutters")
    assert shutter_m.raw_value == 28.0 # 4 * 7
    assert shutter_m.calculated_quantity == 28.0 * 1.05

def test_estimate_flooring_quantities():
    estimator = QuantityEstimator()
    m = estimator.estimate_flooring_quantities(100.0)
    assert m.raw_value == 100.0
    assert m.calculated_quantity == 108.0
