from typing import List, Dict, Any, Tuple
from src.vendor_ai.models.vendor_models import ProductMetadata, PricingTier
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine

class CompatibilityEngine:
    def __init__(self):
        self.trace_engine = RecommendationTraceEngine()

    def check_compatibility(self, product_a: Dict[str, Any], product_b: Dict[str, Any]) -> Dict[str, Any]:
        """
        Checks compatibility between two products/materials.
        """
        # Example products could be material name and style/context
        mat_a = product_a.get("material", "").upper()
        mat_b = product_b.get("material", "").upper()
        style = product_a.get("style", "").upper()
        
        score = 1.0
        logic = []
        is_compatible = True

        # Style compatibility
        if style:
            if "MODERN" in style and "ORNATE" in mat_b:
                score *= 0.5
                logic.append(f"Style mismatch: {style} vs {mat_b}")
            elif "MINIMAL" in style and "MATTE" in mat_b:
                score *= 1.2
                logic.append(f"Style synergy: {style} + {mat_b}")

        # Material conflicts
        if "MDF" in mat_a and "HIGH_MOISTURE" in product_b.get("environment", ""):
            score *= 0.2
            is_compatible = False
            logic.append("Conflict: MDF is not suitable for high moisture environments.")
        
        if "MARBLE" in mat_a and "BRASS" in mat_b:
            score *= 1.3
            logic.append("Synergy: Marble and brass are luxury compatible.")

        trace = self.trace_engine.generate_trace(
            "COMPATIBILITY_CHECK", 
            f"{product_a.get('id', 'A')}_{product_b.get('id', 'B')}",
            logic
        )

        return {
            "is_compatible": is_compatible,
            "compatibility_score": min(score, 1.0),
            "trace": trace
        }

    def check_style_alignment(self, product: Dict[str, Any], target_style: str) -> Tuple[float, List[str]]:
        score = 0.5
        logic = []
        
        prod_style_tags = product.get("style_tags", [])
        if target_style.upper() in [tag.upper() for tag in prod_style_tags]:
            score = 0.95
            logic.append(f"Direct style match: {target_style}")
        else:
            # Heuristics
            if target_style.upper() == "MODERN_LUXURY" and any(tag in ["VENEER", "MARBLE", "BRASS"] for tag in prod_style_tags):
                score = 0.9
                logic.append(f"Indirect match for {target_style} via luxury materials.")
            elif target_style.upper() == "MINIMALIST" and "MATTE" in prod_style_tags:
                score = 0.85
                logic.append(f"Minimalist alignment via matte finish.")
        
        return score, logic
