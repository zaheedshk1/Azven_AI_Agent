from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine
from src.vendor_ai.database.pricing_catalog import PricingCatalog

class BudgetOptimizationEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def optimize_budget(self, items: List[Dict[str, Any]], target_saving: float) -> Dict[str, Any]:
        """
        Suggests substitutions to reach a target saving while preserving design intent.
        """
        logic = [f"Target saving: {target_saving}"]
        optimizations = []
        total_saving = 0
        
        for item in items:
            name = item.get("name", "").upper()
            cost = item.get("final_estimated_price", item.get("cost", 0))
            
            # Smart substitutions
            if "ITALIAN MARBLE" in name and total_saving < target_saving:
                saving = cost * 0.45
                optimizations.append({
                    "original": item["name"],
                    "substitution": "Indian Statuario Marble",
                    "saving": saving,
                    "reason": "Preserves luxury aesthetic with 45% lower cost."
                })
                total_saving += saving
                logic.append(f"Substituted Italian Marble with Indian alternative. Saving: {saving}")

            elif "SOLID TEAK" in name and total_saving < target_saving:
                saving = cost * 0.6
                optimizations.append({
                    "original": item["name"],
                    "substitution": "Teak Veneer on HDHMR",
                    "saving": saving,
                    "reason": "Maintains teak finish look while reducing structural cost by 60%."
                })
                total_saving += saving
                logic.append(f"Substituted Solid Teak with Veneer. Saving: {saving}")

        trace = self.trace_engine.generate_trace(
            "BUDGET_OPTIMIZATION",
            "MULTI_ITEM",
            logic,
            {"total_saving": total_saving}
        )

        return {
            "optimizations": optimizations,
            "total_estimated_saving": total_saving,
            "target_reached": total_saving >= target_saving,
            "logic": logic,
            "trace": trace
        }
