import pytest
from src.vendor_ai.pricing.vendor_pricing_engine import VendorPricingEngine
from src.vendor_ai.pricing.regional_pricing_engine import RegionalPricingEngine
from src.vendor_ai.pricing.brand_tier_pricing_engine import BrandTierPricingEngine
from src.vendor_ai.pricing.procurement_forecasting_engine import ProcurementForecastingEngine
from src.vendor_ai.pricing.fluctuation_tracking_engine import FluctuationTrackingEngine
from src.vendor_ai.pricing.budget_optimization_engine import BudgetOptimizationEngine
from src.vendor_ai.pricing.vendor_comparison_engine import VendorComparisonEngine
from src.vendor_ai.pricing.affordability_engine import AffordabilityEngine
from src.vendor_ai.pricing.phase_planning_engine import PhasePlanningEngine
from src.vendor_ai.services.procurement_pricing_service import ProcurementPricingService
from src.vendor_ai.orchestration.pricing_orchestrator import PricingOrchestrator

def test_vendor_pricing_engine():
    engine = VendorPricingEngine()
    product = {"id": "P1", "name": "Marble", "base_price_sqft": 100}
    res = engine.calculate_vendor_price(product, "RETAILER")
    assert res["final_price"] == 135
    assert "RETAILER" in res["logic"][1]

def test_regional_pricing_engine():
    engine = RegionalPricingEngine()
    res = engine.apply_regional_adjustment(1000, "MUMBAI")
    assert res["adjusted_price"] == 1250
    assert res["trace"].subject_id == "MUMBAI"

def test_brand_tier_pricing_engine():
    engine = BrandTierPricingEngine()
    res = engine.calculate_brand_premium(1000, "LUXURY")
    assert res["final_price"] == 1600
    assert "LUXURY" in res["logic"][1]

def test_procurement_forecasting_engine():
    engine = ProcurementForecastingEngine()
    res = engine.forecast_procurement_cost(100000, 12)
    assert res["forecasted_total"] > 100000
    assert res["risk_score"] == 0.6

def test_fluctuation_tracking_engine():
    engine = FluctuationTrackingEngine()
    res = engine.track_fluctuations("NATURAL_STONE")
    assert res["volatility"] == 0.45
    assert res["status"] == "HIGHLY_VOLATILE"

def test_budget_optimization_engine():
    engine = BudgetOptimizationEngine()
    items = [
        {"name": "Italian Marble", "cost": 100000},
        {"name": "Solid Teak", "cost": 50000}
    ]
    res = engine.optimize_budget(items, 30000)
    assert len(res["optimizations"]) >= 1
    assert res["total_estimated_saving"] > 0

def test_vendor_comparison_engine():
    engine = VendorComparisonEngine()
    vendors = [
        {"id": "V1", "name": "Vendor A", "price": 1000, "reliability": 0.9, "lead_time": 10},
        {"id": "V2", "name": "Vendor B", "price": 1200, "reliability": 0.95, "lead_time": 5}
    ]
    res = engine.compare_vendors("P1", vendors)
    assert len(res["ranked_vendors"]) == 2
    assert res["ranked_vendors"][0]["score"] > 0

def test_affordability_engine():
    engine = AffordabilityEngine()
    selections = [
        {"name": "Item 1", "cost": 600000, "tier": "LUXURY"},
        {"name": "Item 2", "cost": 500000}
    ]
    res = engine.check_affordability(selections, 400000)
    assert res["is_affordable"] is False
    assert any("Luxury selections detected" in w for w in res["warnings"])

def test_phase_planning_engine():
    engine = PhasePlanningEngine()
    items = [
        {"name": "Wires", "category": "ELECTRICAL", "cost": 10000},
        {"name": "Tiles", "category": "FLOORING", "cost": 20000},
        {"name": "Sofa", "category": "FURNITURE", "cost": 30000}
    ]
    res = engine.create_procurement_plan(items, 100000)
    assert len(res["phases"]["PHASE_1"]["items"]) == 1
    assert len(res["phases"]["PHASE_2"]["items"]) == 1
    assert len(res["phases"]["PHASE_3"]["items"]) == 1

def test_procurement_pricing_service():
    service = ProcurementPricingService()
    product = {"id": "MAT_MARBLE_ITALIAN", "name": "Italian Statuario Marble", "base_price_sqft": 850, "brand_tier": "LUXURY"}
    context = {"vendor_type": "RETAILER", "city": "MUMBAI"}
    
    res = service.analyze_pricing(product, context)
    # 850 * 1.35 (Retailer) * 1.25 (Mumbai) * 1.6 (Luxury)
    expected_price = 850 * 1.35 * 1.25 * 1.6
    assert res["final_price"] == pytest.approx(expected_price)

def test_pricing_orchestrator():
    orchestrator = PricingOrchestrator()
    selections = [
        {"id": "P1", "name": "Item 1", "category": "ELECTRICAL", "base_price_sqft": 10000, "vendor_type": "RETAILER", "brand_tier": "PREMIUM"},
        {"id": "P2", "name": "Item 2", "category": "FLOORING", "base_price_sqft": 20000, "vendor_type": "RETAILER", "brand_tier": "PREMIUM"}
    ]
    context = {"total_budget": 50000, "city": "MUMBAI", "timeline_months": 6}
    res = orchestrator.generate_procurement_strategy(selections, context)
    
    assert res["status"] == "SUCCESS"
    assert len(res["analyzed_items"]) == 2
    assert "affordability_analysis" in res
    assert "phasing_plan" in res
    assert "forecast" in res
    assert "fluctuations" in res
    assert "orchestration_trace" in res
    assert res["optimization"] is not None # Because total_cost > 50000
