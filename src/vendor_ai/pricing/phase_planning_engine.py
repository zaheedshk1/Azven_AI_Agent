from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine

class PhasePlanningEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def create_procurement_plan(self, items: List[Dict[str, Any]], total_budget: float) -> Dict[str, Any]:
        """
        Optimizes budget distribution and procurement sequence.
        """
        logic = ["Initiating phased procurement planning."]
        phases = {
            "PHASE_1": {"name": "Structural & Utilities", "items": [], "estimated_cost": 0},
            "PHASE_2": {"name": "Surfaces & Finishes", "items": [], "estimated_cost": 0},
            "PHASE_3": {"name": "Furniture & Decor", "items": [], "estimated_cost": 0}
        }
        
        # Simple category-based phasing
        category_map = {
            "ELECTRICAL": "PHASE_1",
            "PLUMBING": "PHASE_1",
            "FLOORING": "PHASE_2",
            "WALL_FINISHES": "PHASE_2",
            "CEILING": "PHASE_2",
            "FURNITURE": "PHASE_3",
            "DECOR": "PHASE_3",
            "LIGHTING": "PHASE_3"
        }
        
        for item in items:
            cat = item.get("category", "").upper()
            target_phase = category_map.get(cat, "PHASE_3")
            phases[target_phase]["items"].append(item)
            phases[target_phase]["estimated_cost"] += item.get("final_estimated_price", item.get("cost", 0))
            
        logic.append(f"Distributed {len(items)} items across 3 procurement phases.")
        
        trace = self.trace_engine.generate_trace(
            "PHASE_PLANNING",
            "GLOBAL",
            logic,
            {"num_phases": 3}
        )

        return {
            "phases": phases,
            "logic": logic,
            "trace": trace
        }
