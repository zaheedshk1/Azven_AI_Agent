from typing import List, Dict, Any
from ..models.optimization_models import SpatialEfficiencyMetrics

class EfficiencyEngine:
    """
    Analyzes usable vs wasted space and circulation ratios.
    """
    def calculate_metrics(self, elements: List[Dict[str, Any]]) -> SpatialEfficiencyMetrics:
        total_area = 0.0
        usable_area = 0.0
        circulation_area = 0.0
        
        for e in elements:
            area = e.get("area_sqm", 0)
            total_area += area
            
            if e.get("type") in ["ROOM", "BEDROOM", "KITCHEN", "LIVING"]:
                usable_area += e.get("usable_area_sqm", area)
            elif e.get("type") in ["CORRIDOR", "STAIR", "LOBBY"]:
                circulation_area += area
                
        wasted_area = total_area - usable_area - circulation_area
        
        efficiency_ratio = usable_area / total_area if total_area > 0 else 0.0
        
        return SpatialEfficiencyMetrics(
            total_area_sqm=total_area,
            usable_area_sqm=usable_area,
            circulation_area_sqm=circulation_area,
            wasted_area_sqm=max(0.0, wasted_area),
            efficiency_ratio=efficiency_ratio
        )
