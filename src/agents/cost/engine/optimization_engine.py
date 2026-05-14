from typing import List, Dict, Any
from ..models.cost_models import CostOptimization, MaterialAnalysis, BOQItem

class OptimizationEngine:
    """
    Generates cost-saving alternatives and material replacement suggestions.
    """
    def optimize(self, materials: List[MaterialAnalysis], boq: List[BOQItem]) -> List[CostOptimization]:
        opts = []
        
        # 1. Luxury material substitution
        for mat in materials:
            if mat.classification == "LUXURY":
                if mat.material_id == "MARBLE":
                    opts.append(CostOptimization(
                        original_item="MARBLE",
                        suggested_alternative="ENGINEERED_STONE",
                        potential_saving=0.4, # 40% saving
                        impact="Maintains high-end look with increased durability."
                    ))
                elif mat.material_id == "VENEER":
                    opts.append(CostOptimization(
                        original_item="VENEER",
                        suggested_alternative="LAMINATE",
                        potential_saving=0.6,
                        impact="Significant cost reduction, slightly reduced texture depth."
                    ))

        # 2. Area-based optimization (symbolic)
        total_cost = sum(item.total for item in boq)
        for item in boq:
            if item.category == "Flooring" and item.total > total_cost * 0.5:
                opts.append(CostOptimization(
                    original_item="Premium Flooring",
                    suggested_alternative="Zoned Flooring (Select Luxury areas)",
                    potential_saving=0.2,
                    impact="Reduces cost by applying premium materials only in visible zones."
                ))
                
        return opts
