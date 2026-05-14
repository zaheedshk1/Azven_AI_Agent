from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine
from src.vendor_ai.database.regional_price_index import RegionalPriceIndex

class RegionalPricingEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def apply_regional_adjustment(self, price: float, city: str) -> Dict[str, Any]:
        """
        Adjusts price based on regional indices.
        """
        multiplier = RegionalPriceIndex.get_multiplier(city)
        final_price = price * multiplier
        logic = [f"Adjusted price from {price} to {final_price} for city {city} (Index: {multiplier})"]

        trace = self.trace_engine.generate_trace(
            "REGIONAL_ADJUSTMENT",
            city,
            logic,
            {"regional_multiplier": multiplier, "adjusted_price": final_price}
        )

        return {
            "adjusted_price": final_price,
            "logic": logic,
            "trace": trace
        }
