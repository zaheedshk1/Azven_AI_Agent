import pytest
from src.interior_ai.boq.budget_classifier import BudgetClassifier
from src.interior_ai.models.boq_models import BudgetTier

def test_classify_budget():
    classifier = BudgetClassifier()
    assert classifier.classify_budget(500) == BudgetTier.ECONOMY
    assert classifier.classify_budget(3000) == BudgetTier.PREMIUM
    assert classifier.classify_budget(15000) == BudgetTier.ULTRA_LUXURY

def test_material_choice_by_tier():
    classifier = BudgetClassifier()
    assert classifier.get_material_choice("FLOORING", BudgetTier.LUXURY) == "marble_italian"
    assert classifier.get_material_choice("FLOORING", BudgetTier.ECONOMY) == "vitrified_tiles_basic"
