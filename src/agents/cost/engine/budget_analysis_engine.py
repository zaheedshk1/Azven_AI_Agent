from typing import List, Dict, Any
from ..models.cost_models import BudgetAnalysis, BOQItem

class BudgetAnalysisEngine:
    """
    Detects budget overruns and cost-heavy zones.
    """
    def analyze(self, boq: List[BOQItem], budget_limit: float) -> BudgetAnalysis:
        total_cost = sum(item.total for item in boq)
        overrun = max(0, total_cost - budget_limit)
        status = "WITHIN_BUDGET" if overrun == 0 else "OVER_BUDGET"
        
        # Sort items by total to find cost-heavy categories
        sorted_items = sorted(boq, key=lambda x: x.total, reverse=True)
        cost_heavy_zones = [item.category for item in sorted_items[:2] if item.total > total_cost * 0.3]
        
        return BudgetAnalysis(
            total_estimated_cost=total_cost,
            budget_limit=budget_limit,
            overrun=overrun,
            status=status,
            cost_heavy_zones=cost_heavy_zones
        )
