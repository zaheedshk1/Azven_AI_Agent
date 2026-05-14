import pytest
from src.client_ai.financial.engines.segmentation_engine import BudgetSegmentationEngine
from src.client_ai.financial.models.financial_models import BudgetTier

def test_budget_segmentation_economy():
    engine = BudgetSegmentationEngine()
    client_data = {
        "client_id": "test_1",
        "total_budget": 1000000,
        "project_area": 1000,
        "preferences": {"materials": ["Vitrified Tiles", "Laminate"]}
    }
    profile = engine.classify_client(client_data)
    assert profile.tier == BudgetTier.ECONOMY
    assert profile.spending_comfort == 0.5

def test_budget_segmentation_luxury():
    engine = BudgetSegmentationEngine()
    client_data = {
        "client_id": "test_2",
        "total_budget": 10000000,
        "project_area": 1000,
        "preferences": {"materials": ["Italian Marble", "Solid Teak", "Automation"]}
    }
    profile = engine.classify_client(client_data)
    assert profile.tier == BudgetTier.LUXURY
    assert profile.luxury_tendency > 0.8
    assert "High luxury tendency" in profile.tier_logic[-1]
