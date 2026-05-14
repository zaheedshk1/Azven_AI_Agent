import pytest
from src.interior_ai.boq.pricing_engine import PricingEngine
from src.interior_ai.models.boq_models import BudgetTier, ExecutionType

def test_material_pricing():
    engine = PricingEngine()
    price_luxury = engine.get_material_price("flooring_material", BudgetTier.LUXURY)
    assert price_luxury == 450.0
    
    price_economy = engine.get_material_price("wall_paint", BudgetTier.ECONOMY)
    assert price_economy == 25.0

def test_labor_rates():
    engine = PricingEngine()
    rate = engine.get_labor_rate(ExecutionType.CARPENTRY)
    assert rate == 120.0
