from typing import List, Dict, Any
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine

class VendorRecommender:
    def __init__(self):
        self.trace_engine = RecommendationTraceEngine()

    def recommend_vendors(self, context: Dict[str, Any], vendors: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Recommends vendors based on location, tier, and specialty.
        """
        target_location = context.get("location", "")
        target_tier = context.get("budget_tier", "MID-RANGE").upper()
        
        logic = [f"Filtering {len(vendors)} vendors for location '{target_location}' and tier '{target_tier}'."]
        recommendations = []

        for vendor in vendors:
            v_score = 1.0
            v_logic = []
            
            if target_location and target_location.lower() != vendor.get("location", "").lower():
                v_score *= 0.7
                v_logic.append("Vendor location mismatch, but still considered.")
            
            if target_tier == vendor.get("tier", "").upper():
                v_score *= 1.2
                v_logic.append("Perfect tier alignment.")
            
            reliability = vendor.get("reliability_score", 0.9)
            v_score *= reliability

            if v_score > 0.6:
                recommendations.append({
                    "vendor": vendor,
                    "score": round(v_score, 2),
                    "reasoning": v_logic
                })

        recommendations.sort(key=lambda x: x["score"], reverse=True)
        logic.append(f"Ranked {len(recommendations)} vendors.")
        
        trace = self.trace_engine.generate_trace("VENDOR_RECOMMENDATION", "MULTI", logic)

        return {
            "recommendations": recommendations,
            "trace": trace
        }
