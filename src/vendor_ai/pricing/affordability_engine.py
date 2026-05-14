from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine

class AffordabilityEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def check_affordability(self, selections: List[Dict[str, Any]], client_budget: float) -> Dict[str, Any]:
        """
        Detects unrealistic budgets or luxury mismatches.
        """
        logic = [f"Checking affordability for budget: {client_budget}"]
        total_cost = sum(s.get("final_estimated_price", s.get("cost", 0)) for s in selections)
        logic.append(f"Total selection cost: {total_cost}")
        
        is_affordable = total_cost <= client_budget
        warnings = []
        
        if total_cost > client_budget * 1.5:
            warnings.append("CRITICAL: Budget mismatch. Selections are 50%+ over budget.")
            logic.append("Detected severe over-budget selection.")
        elif total_cost > client_budget:
            warnings.append("WARNING: Selections slightly over budget.")
            logic.append("Detected moderate over-budget selection.")

        # Luxury mismatch check
        has_luxury = any(s.get("tier") == "LUXURY" for s in selections)
        if has_luxury and client_budget < 500000:
            warnings.append("STRATEGIC: Luxury selections detected in a limited budget context.")
            logic.append("Luxury mismatch: Luxury items found in economy/mid-range budget.")

        trace = self.trace_engine.generate_trace(
            "AFFORDABILITY_CHECK",
            "GLOBAL",
            logic,
            {"is_affordable": is_affordable, "overage": max(0, total_cost - client_budget)}
        )

        return {
            "is_affordable": is_affordable,
            "total_cost": total_cost,
            "warnings": warnings,
            "logic": logic,
            "trace": trace
        }
