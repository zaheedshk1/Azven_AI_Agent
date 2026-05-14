from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class FunctionalCompatibilityEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def check_functional_compatibility(self, product_a: Dict[str, Any], product_b: Dict[str, Any]) -> Dict[str, Any]:
        """
        Reasons about the functional synergy of two products.
        """
        category_a = product_a.get("category", "").upper()
        category_b = product_b.get("category", "").upper()
        
        score = 1.0
        logic = []

        if category_a == "MODULAR_KITCHEN" and category_b == "HARDWARE":
            score *= 1.3
            logic.append("Functional Synergy: Kitchen units require specialized hardware.")
        
        if category_a == "FLOORING" and category_b == "SANITARY":
            score *= 1.1
            logic.append("Functional Alignment: Bathroom flooring paired with sanitary fixtures.")

        if product_a.get("smart_ready") and product_b.get("smart_ready"):
            score *= 1.2
            logic.append("Technological Synergy: Both products are smart-home ready.")

        if product_a.get("voltage") and product_b.get("voltage") and product_a.get("voltage") != product_b.get("voltage"):
            score *= 0.1
            logic.append(f"Critical Conflict: Voltage mismatch ({product_a.get('voltage')}V vs {product_b.get('voltage')}V).")

        trace = self.trace_engine.generate_trace(
            "FUNCTIONAL_COMPATIBILITY_CHECK",
            f"{product_a.get('id', 'P_A')}_{product_b.get('id', 'P_B')}",
            logic
        )

        return {
            "score": min(score, 1.3),
            "logic": logic,
            "trace": trace
        }
