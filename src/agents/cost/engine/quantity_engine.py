from typing import Dict, Any, List
from ..models.cost_models import QuantityResult

class QuantityEngine:
    """
    Deterministic quantity calculations for BOQ.
    """
    def calculate_quantities(self, data: Dict[str, Any]) -> List[QuantityResult]:
        rooms = data.get("rooms", [])
        results = []
        
        # 1. Flooring Quantities (sqm)
        total_floor_area = sum(r.get("area", 0) for r in rooms)
        results.append(QuantityResult(
            category="Flooring",
            value=total_floor_area,
            unit="sqm",
            details={r.get("name", "Unknown"): r.get("area", 0) for r in rooms}
        ))
        
        # 2. Wall Area (Paint/Plaster) - Approx based on perimeter * height
        total_wall_area = 0
        wall_details = {}
        for r in rooms:
            perimeter = r.get("perimeter", 0)
            height = r.get("height", 2700) / 1000.0 # m
            area = (perimeter / 1000.0) * height
            total_wall_area += area
            wall_details[r.get("name", "Unknown")] = area
            
        results.append(QuantityResult(
            category="Wall_Finish",
            value=total_wall_area,
            unit="sqm",
            details=wall_details
        ))
        
        # 3. Door/Window counts
        total_doors = sum(r.get("door_count", 0) for r in rooms)
        results.append(QuantityResult(
            category="Doors",
            value=float(total_doors),
            unit="nos"
        ))

        return results
