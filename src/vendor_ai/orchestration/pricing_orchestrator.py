from typing import List, Dict, Any
from src.vendor_ai.services.procurement_pricing_service import ProcurementPricingService
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine

class PricingOrchestrator:
    def __init__(self):
        self.service = ProcurementPricingService()
        self.trace_engine = PricingTraceEngine()

    def generate_procurement_strategy(self, selections: List[Dict[str, Any]], context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Orchestrates full procurement financial strategy.
        """
        logic = ["Initiating multi-dimensional pricing orchestration."]
        budget = context.get("total_budget", 1000000)
        city = context.get("city", "MUMBAI")
        timeline = context.get("timeline_months", 12)
        
        # 1. Analyze existing pricing
        analyzed_items = []
        for item in selections:
            result = self.service.analyze_pricing(item, {"vendor_type": item.get("vendor_type", "RETAILER"), "city": city})
            item["final_estimated_price"] = result["final_price"]
            item["pricing_breakdown"] = result["breakdown"]
            analyzed_items.append(item)
        
        # 2. Affordability
        affordability = self.service.check_affordability(analyzed_items, budget)
        logic.append(f"Affordability status: {affordability['is_affordable']}")

        # 3. Phasing
        phasing = self.service.plan_phases(analyzed_items, budget)
        logic.append("Generated phased procurement strategy.")

        # 4. Forecasting
        total_cost = affordability["total_cost"]
        forecast = self.service.get_forecast(total_cost, timeline)
        logic.append(f"Forecasting complete: Estimated cost in {timeline} months is {forecast['forecasted_total']}")

        # 5. Fluctuation Tracking
        fluctuations = {}
        categories = set(item.get("category") for item in analyzed_items if item.get("category"))
        for cat in categories:
            fluctuations[cat] = self.service.track_fluctuation(cat)
        logic.append(f"Tracked price fluctuations for {len(categories)} categories.")

        # 6. Optimization (if over budget)
        optimization = None
        if not affordability["is_affordable"]:
            overage = total_cost - budget
            optimization = self.service.optimize(analyzed_items, overage)
            logic.append(f"Budget exceeded. Suggested {len(optimization['optimizations'])} optimizations.")

        # 7. Global trace
        trace = self.trace_engine.generate_trace(
            "PRICING_ORCHESTRATION",
            "MULTI_ITEM",
            logic,
            {"total_cost": total_cost, "forecasted_total": forecast["forecasted_total"], "budget": budget}
        )

        return {
            "analyzed_items": analyzed_items,
            "affordability_analysis": affordability,
            "phasing_plan": phasing,
            "forecast": forecast,
            "fluctuations": fluctuations,
            "optimization": optimization,
            "orchestration_trace": trace,
            "status": "SUCCESS"
        }
