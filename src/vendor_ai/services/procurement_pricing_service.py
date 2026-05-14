from typing import List, Dict, Any
from src.vendor_ai.pricing.vendor_pricing_engine import VendorPricingEngine
from src.vendor_ai.pricing.regional_pricing_engine import RegionalPricingEngine
from src.vendor_ai.pricing.brand_tier_pricing_engine import BrandTierPricingEngine
from src.vendor_ai.pricing.procurement_forecasting_engine import ProcurementForecastingEngine
from src.vendor_ai.pricing.fluctuation_tracking_engine import FluctuationTrackingEngine
from src.vendor_ai.pricing.budget_optimization_engine import BudgetOptimizationEngine
from src.vendor_ai.pricing.vendor_comparison_engine import VendorComparisonEngine
from src.vendor_ai.pricing.affordability_engine import AffordabilityEngine
from src.vendor_ai.pricing.phase_planning_engine import PhasePlanningEngine

class ProcurementPricingService:
    def __init__(self):
        self.vendor_engine = VendorPricingEngine()
        self.regional_engine = RegionalPricingEngine()
        self.brand_engine = BrandTierPricingEngine()
        self.forecast_engine = ProcurementForecastingEngine()
        self.fluctuation_engine = FluctuationTrackingEngine()
        self.optimization_engine = BudgetOptimizationEngine()
        self.comparison_engine = VendorComparisonEngine()
        self.affordability_engine = AffordabilityEngine()
        self.phase_engine = PhasePlanningEngine()

    def analyze_pricing(self, product: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        vendor_type = context.get("vendor_type", "RETAILER")
        city = context.get("city", "MUMBAI")
        brand_tier = product.get("brand_tier", "PREMIUM")
        
        # 1. Vendor pricing
        v_result = self.vendor_engine.calculate_vendor_price(product, vendor_type)
        
        # 2. Regional adjustment
        r_result = self.regional_engine.apply_regional_adjustment(v_result["final_price"], city)
        
        # 3. Brand premium
        b_result = self.brand_engine.calculate_brand_premium(r_result["adjusted_price"], brand_tier)
        
        return {
            "final_price": b_result["final_price"],
            "breakdown": {
                "vendor_pricing": v_result,
                "regional_pricing": r_result,
                "brand_pricing": b_result
            }
        }

    def get_procurement_pricing(self, products: List[Dict[str, Any]], city: str) -> Dict[str, Any]:
        """Calculates aggregate pricing for multiple products."""
        results = []
        total = 0.0
        for p in products:
            res = self.analyze_pricing(p, {"city": city})
            results.append({
                "product_id": p.get("id"),
                "pricing": res
            })
            total += res["final_price"]
        
        return {
            "item_pricing": results,
            "total_procurement_cost": total,
            "city": city
        }

    def get_forecast(self, current_total: float, months: int) -> Dict[str, Any]:
        return self.forecast_engine.forecast_procurement_cost(current_total, months)

    def track_fluctuation(self, category: str) -> Dict[str, Any]:
        return self.fluctuation_engine.track_fluctuations(category)

    def optimize(self, items: List[Dict[str, Any]], target: float) -> Dict[str, Any]:
        return self.optimization_engine.optimize_budget(items, target)

    def compare(self, item_id: str, vendors: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.comparison_engine.compare_vendors(item_id, vendors)

    def check_affordability(self, selections: List[Dict[str, Any]], budget: float) -> Dict[str, Any]:
        return self.affordability_engine.check_affordability(selections, budget)

    def plan_phases(self, items: List[Dict[str, Any]], budget: float) -> Dict[str, Any]:
        return self.phase_engine.create_procurement_plan(items, budget)
