from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine

class VendorPricingEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def calculate_vendor_price(self, product: Dict[str, Any], vendor_type: str) -> Dict[str, Any]:
        """
        Adjusts price based on vendor type (Manufacturer, Wholesaler, Retailer).
        """
        base_price = product.get("base_price_sqft", 0)
        logic = [f"Base price: {base_price} for {product.get('name')}"]
        
        # Vendor markup logic
        multipliers = {
            "MANUFACTURER": 1.0,   # Direct
            "WHOLESALER": 1.15,    # 15% markup
            "RETAILER": 1.35,      # 35% markup
            "IMPORTED_SUPPLIER": 1.5, # High logistics/duty
            "LOCAL_SUPPLIER": 1.05    # Minimal logistics
        }
        
        multiplier = multipliers.get(vendor_type.upper(), 1.2)
        final_price = base_price * multiplier
        logic.append(f"Applied vendor markup of {multiplier} for {vendor_type}")

        trace = self.trace_engine.generate_trace(
            "VENDOR_PRICING",
            product.get("id", "PROD"),
            logic,
            {"final_price": final_price, "markup": multiplier}
        )

        return {
            "final_price": final_price,
            "logic": logic,
            "trace": trace
        }
