from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement

class WallFinishEngine:
    """
    Calculates wall paneling, wallpaper, and specialized finish requirements.
    """
    
    def estimate_wall_finish(self, perimeter_rft: float, height_ft: float = 10.0, finish_type: str = "Wallpaper") -> List[QuantityMeasurement]:
        total_wall_area = perimeter_rft * height_ft
        
        if finish_type.upper() == "WALLPAPER":
            # Standard roll covers ~50 sqft
            return [
                QuantityMeasurement(
                    item_id="wallpaper_rolls",
                    raw_value=total_wall_area / 50,
                    wastage_factor=1.1,
                    calculated_quantity=int((total_wall_area / 50) * 1.1) + 1,
                    unit="nos",
                    formula_used="wall_area / 50 sqft per roll * 1.1"
                )
            ]
        elif "PANELING" in finish_type.upper():
            return [
                QuantityMeasurement(
                    item_id="wall_paneling_area",
                    raw_value=total_wall_area,
                    wastage_factor=1.15,
                    calculated_quantity=total_wall_area * 1.15,
                    unit="sqft",
                    formula_used="wall_area * 1.15"
                )
            ]
            
        return []
