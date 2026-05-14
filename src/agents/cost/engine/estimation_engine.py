from typing import List, Dict, Any
from ..models.cost_models import BOQItem, EstimationSummary

class EstimationEngine:
    """
    Area-wise construction estimates and cost-per-sqft analysis.
    """
    def estimate(self, boq: List[BOQItem], total_area_sqm: float) -> EstimationSummary:
        total_cost = sum(item.total for item in boq)
        
        # Convert sqm to sqft (approx 10.764)
        total_area_sqft = total_area_sqm * 10.764
        cost_per_sqft = total_cost / max(1, total_area_sqft)
        
        package_breakdown = {}
        for item in boq:
            package_breakdown[item.category] = package_breakdown.get(item.category, 0) + item.total
            
        return EstimationSummary(
            total_cost=total_cost,
            cost_per_sqft=cost_per_sqft,
            package_breakdown=package_breakdown
        )
