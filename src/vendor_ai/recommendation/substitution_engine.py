from typing import List, Dict, Any
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine

class SubstitutionEngine:
    def __init__(self):
        self.trace_engine = RecommendationTraceEngine()

    def find_substitutions(self, product: Dict[str, Any], goal: str = "COST_OPTIMIZATION") -> Dict[str, Any]:
        """
        Finds alternative products based on goals (cost, lead time, etc.)
        """
        original_name = product.get("name", "Product")
        logic = []
        substitutions = []

        if goal == "COST_OPTIMIZATION":
            if "ITALIAN MARBLE" in original_name.upper():
                substitutions.append({
                    "name": "Indian Statuario Marble",
                    "reason": "Preserves luxury look while reducing cost by 40%",
                    "impact": "Significant cost saving, slightly higher maintenance"
                })
                logic.append("Substituted Italian Marble with Indian alternative for cost optimization.")
            
            elif "SOLID WOOD" in original_name.upper():
                substitutions.append({
                    "name": "HDHMR with Premium Veneer",
                    "reason": "Cost-effective alternative with similar aesthetic",
                    "impact": "Lower cost, better moisture resistance"
                })
                logic.append("Substituted Solid Wood with Veneer on HDHMR.")

        elif goal == "PROCUREMENT_FEASIBILITY":
            if product.get("lead_time_days", 0) > 30:
                substitutions.append({
                    "name": f"Local Alternative for {original_name}",
                    "reason": "Reduces lead time from 45 days to 7 days",
                    "impact": "Immediate availability"
                })
                logic.append(f"Recommended local alternative due to high lead time ({product.get('lead_time_days')} days).")

        trace = self.trace_engine.generate_trace(
            "SUBSTITUTION_ANALYSIS",
            product.get("id", "PROD_UNKNOWN"),
            logic
        )

        return {
            "original_product": original_name,
            "substitution_goal": goal,
            "substitutions": substitutions,
            "trace": trace
        }
