import pytest
from src.client_ai.financial.engines.luxury_balancer import LuxuryBudgetBalancer
from src.client_ai.financial.engines.expectation_engine import CostExpectationEngine
from src.client_ai.financial.engines.upgrade_downgrade_engine import UpgradeDowngradeEngine
from src.client_ai.financial.engines.roi_engine import ROIRecommendationEngine
from src.client_ai.financial.engines.conflict_engine import FinancialConflictEngine
from src.client_ai.financial.engines.phase_planner import ExecutionPhasePlanner
from src.client_ai.financial.models.financial_models import BudgetTier, ClientBudgetProfile, BudgetExpectation

def test_luxury_balance():
    balancer = LuxuryBudgetBalancer()
    profile = ClientBudgetProfile(
        client_id="test", tier=BudgetTier.ECONOMY, spending_comfort=0.5, 
        luxury_tendency=0.2, affordability_limit=1100000, tier_logic=[]
    )
    desires = ["Italian Marble flooring", "Smart Automation"]
    result = balancer.balance(profile, desires)
    assert len(result["mismatches"]) > 0
    assert any("marble" in s.original_item.lower() for s in result["suggestions"])

def test_cost_expectation():
    engine = CostExpectationEngine()
    client_data = {"total_budget": 500000, "project_area": 1000}
    expectation = engine.evaluate_expectations(client_data, BudgetTier.MID_RANGE)
    assert expectation.mismatch_detected is True
    assert expectation.realism_score < 0.5

def test_upgrade_downgrade():
    engine = UpgradeDowngradeEngine()
    items = ["Teak Wardrobe", "Lighting"]
    results_economy = engine.suggest_changes(BudgetTier.ECONOMY, items)
    assert len(results_economy["downgrades"]) > 0
    
    results_luxury = engine.suggest_changes(BudgetTier.LUXURY, items)
    assert len(results_luxury["upgrades"]) > 0

def test_roi_analysis():
    engine = ROIRecommendationEngine()
    items = ["Master Wardrobe", "Modular Kitchen", "Imported hidden marble"]
    scores = engine.analyze_roi(BudgetTier.PREMIUM, items)
    assert any(s.item_name == "Modular Storage" and s.score > 0.8 for s in scores)
    assert any(s.item_name == "Premium Hidden Finishes" and s.score < 0.4 for s in scores)

def test_conflict_detection():
    engine = FinancialConflictEngine()
    expectations = BudgetExpectation(
        client_budget=500000, estimated_cost_range=(2000000, 3000000),
        realism_score=0.2, mismatch_detected=True, warnings=[]
    )
    conflicts = engine.detect_conflicts(BudgetTier.ECONOMY, expectations, ["Italian Marble"])
    assert any(c.category == "Budget Overrun" for c in conflicts)
    assert any(c.category == "Material Mismatch" for c in conflicts)

def test_phase_planning():
    engine = ExecutionPhasePlanner()
    plan = engine.create_plan(BudgetTier.ECONOMY, 2000000)
    assert len(plan.phases) == 3
    assert plan.phases[0].priority == "CRITICAL"
    assert plan.phases[2].priority == "DEFERRABLE"
