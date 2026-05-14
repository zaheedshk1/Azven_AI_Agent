from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine
from src.vendor_ai.models.vendor_models import BrandTier

class BrandTierPricingEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def calculate_brand_premium(self, price: float, brand_tier: str) -> Dict[str, Any]:
        """
        Applies brand tier premiums.
        """
        logic = [f"Base price before brand premium: {price}"]
        
        premiums = {
            "LUXURY": 1.6,   # 60% brand premium
            "PREMIUM": 1.25, # 25% brand premium
            "BUDGET": 0.9,   # 10% discount on generic
            "REGIONAL": 1.0,
            "IMPORTED": 1.45
        }
        
        multiplier = premiums.get(brand_tier.upper(), 1.0)
        final_price = price * multiplier
        logic.append(f"Applied brand premium of {multiplier} for tier {brand_tier}")

        trace = self.trace_engine.generate_trace(
            "BRAND_TIER_PRICING",
            brand_tier,
            logic,
            {"brand_premium": multiplier}
        )

        return {
            "final_price": final_price,
            "logic": logic,
            "trace": trace
        }
