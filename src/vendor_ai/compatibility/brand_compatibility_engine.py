from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class BrandCompatibilityEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def check_brand_compatibility(self, brand_a: Dict[str, Any], brand_b: Dict[str, Any]) -> Dict[str, Any]:
        """
        Reasons about the compatibility of two brands.
        """
        tier_a = brand_a.get("tier", "").upper()
        tier_b = brand_b.get("tier", "").upper()
        
        score = 1.0
        logic = []

        if tier_a == tier_b:
            score *= 1.2
            logic.append(f"Tier Harmony: Both brands are {tier_a} tier.")
        elif (tier_a == "LUXURY" and tier_b == "PREMIUM") or (tier_a == "PREMIUM" and tier_b == "LUXURY"):
            score *= 1.0
            logic.append("Tier Alignment: Luxury and Premium brands are generally compatible.")
        elif (tier_a == "LUXURY" and tier_b == "BUDGET") or (tier_a == "BUDGET" and tier_b == "LUXURY"):
            score *= 0.4
            logic.append("Tier Conflict: High contrast between Luxury and Budget brands.")

        if brand_a.get("origin") == "IMPORTED" and brand_b.get("origin") == "IMPORTED":
            score *= 1.1
            logic.append("Origin Synergy: Multiple imported premium brands.")

        trace = self.trace_engine.generate_trace(
            "BRAND_COMPATIBILITY_CHECK",
            f"{brand_a.get('id', 'B_A')}_{brand_b.get('id', 'B_B')}",
            logic
        )

        return {
            "score": min(score, 1.2),
            "logic": logic,
            "trace": trace
        }
