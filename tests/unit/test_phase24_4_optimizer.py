import pytest
from src.interior_ai.boq.cost_optimizer import CostOptimizer
from src.interior_ai.models.boq_models import BudgetTier

def test_cost_optimizations():
    optimizer = CostOptimizer()
    luxury_sug = optimizer.suggest_optimizations(BudgetTier.LUXURY)
    assert len(luxury_sug) > 0
    assert any("Marble" in s.original_item for s in luxury_sug)
    
    mid_sug = optimizer.suggest_optimizations(BudgetTier.MID_RANGE)
    assert any("Ceiling" in s.original_item for s in mid_sug)
