from typing import List, Dict, Any
from ..boq.boq_orchestrator import BOQOrchestrator
from ..models.boq_models import BudgetTier

class OptimizationEstimator:
    """
    Estimates the impact of material and budget tier optimizations.
    """
    
    def __init__(self):
        self.orchestrator = BOQOrchestrator()

    def compare_tier_costs(self, rooms_data: List[Dict[str, Any]]) -> Dict[BudgetTier, float]:
        results = {}
        for tier in BudgetTier:
            boq = self.orchestrator.generate_full_boq("COMPARE", rooms_data, tier)
            results[tier] = boq.grand_total
        return results
