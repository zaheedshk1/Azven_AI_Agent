from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine

class FluctuationTrackingEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def track_fluctuations(self, category: str) -> Dict[str, Any]:
        """
        Analyzes volatility for specific material categories.
        """
        logic = [f"Analyzing fluctuations for {category}"]
        
        volatility_index = {
            "NATURAL_STONE": 0.45,   # High volatility
            "METALS": 0.35,
            "WOOD_DERIVATIVES": 0.15,
            "SANITARY": 0.10,
            "ELECTRICAL": 0.12
        }
        
        volatility = volatility_index.get(category.upper(), 0.2)
        logic.append(f"Volatility index for {category}: {volatility}")
        
        status = "STABLE"
        if volatility > 0.4:
            status = "HIGHLY_VOLATILE"
            logic.append(f"Warning: {category} is prone to significant price shifts.")
        elif volatility > 0.2:
            status = "MODERATELY_VOLATILE"

        trace = self.trace_engine.generate_trace(
            "FLUCTUATION_TRACKING",
            category,
            logic,
            {"volatility": volatility, "status": status}
        )

        return {
            "volatility": volatility,
            "status": status,
            "logic": logic,
            "trace": trace
        }
