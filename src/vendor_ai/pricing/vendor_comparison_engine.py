from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine

class VendorComparisonEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def compare_vendors(self, item_id: str, vendors: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Compares vendors based on price, reliability, and speed.
        """
        logic = [f"Comparing {len(vendors)} vendors for item {item_id}"]
        ranked_vendors = []
        
        for v in vendors:
            # Score calculation
            price_score = 1.0 - (v.get("price", 1000) / 2000) # Simple normalization
            reliability_score = v.get("reliability", 0.9)
            speed_score = 1.0 - (v.get("lead_time", 10) / 30)
            
            final_score = (price_score * 0.4) + (reliability_score * 0.4) + (speed_score * 0.2)
            
            ranked_vendors.append({
                "vendor_id": v["id"],
                "name": v["name"],
                "score": round(final_score, 2),
                "price": v["price"],
                "reliability": reliability_score,
                "lead_time": v["lead_time"]
            })
            
        ranked_vendors.sort(key=lambda x: x["score"], reverse=True)
        logic.append(f"Ranked vendor {ranked_vendors[0]['name']} as top choice.")

        trace = self.trace_engine.generate_trace(
            "VENDOR_COMPARISON",
            item_id,
            logic,
            {"top_vendor": ranked_vendors[0]["vendor_id"]}
        )

        return {
            "ranked_vendors": ranked_vendors,
            "logic": logic,
            "trace": trace
        }
