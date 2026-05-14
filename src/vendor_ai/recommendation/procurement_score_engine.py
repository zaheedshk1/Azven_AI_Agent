from typing import List, Dict, Any
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine

class ProcurementScoreEngine:
    def __init__(self):
        self.trace_engine = RecommendationTraceEngine()

    def calculate_procurement_score(self, product: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculates a comprehensive procurement score for a product based on context.
        """
        logic = []
        base_score = 0.7
        
        # Style Score
        style_score = 1.0
        target_style = context.get("style", "").upper()
        if target_style and target_style in [s.upper() for s in product.get("styles", [])]:
            style_score = 0.95
            logic.append(f"High style match for {target_style}")
        else:
            style_score = 0.5
            logic.append(f"Moderate style alignment for {target_style}")

        # Budget Score
        budget_score = 1.0
        target_budget = context.get("budget_tier", "MID-RANGE").upper()
        prod_tier = product.get("pricing_tier", "MID-RANGE").upper()
        
        if target_budget == prod_tier:
            budget_score = 1.0
            logic.append("Perfect budget alignment.")
        elif target_budget == "LUXURY" and prod_tier == "PREMIUM":
            budget_score = 0.8
            logic.append("Acceptable budget alignment (Premium in Luxury context).")
        elif target_budget == "ECONOMY" and prod_tier == "LUXURY":
            budget_score = 0.1
            logic.append("Budget conflict: Luxury product in Economy context.")

        # Durability & Maintenance
        durability_score = product.get("durability_rating", 0.7)
        maintenance_score = 1.0 - product.get("maintenance_difficulty", 0.3)
        
        # Sustainability
        sustainability_score = product.get("sustainability_score", 0.5)

        # Final Weighted Score
        final_score = (
            style_score * 0.3 +
            budget_score * 0.3 +
            durability_score * 0.15 +
            maintenance_score * 0.15 +
            sustainability_score * 0.1
        )

        trace = self.trace_engine.generate_trace(
            "PROCUREMENT_SCORING",
            product.get("id", "PROD_UNKNOWN"),
            logic
        )

        return {
            "final_score": round(final_score, 2),
            "breakdown": {
                "style_score": style_score,
                "budget_score": budget_score,
                "durability_score": durability_score,
                "maintenance_score": maintenance_score,
                "sustainability_score": sustainability_score
            },
            "recommendation_confidence": 0.92 if final_score > 0.8 else 0.75,
            "trace": trace
        }
