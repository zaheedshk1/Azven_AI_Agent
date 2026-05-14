from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement

class LightingQuantityEngine:
    """
    Estimates lighting fixtures, strips, and drivers based on room area and style.
    """
    
    def estimate_lighting_boq(self, area_sqft: float, perimeter_rft: float, style_name: str = "Standard") -> List[QuantityMeasurement]:
        # Heuristics:
        # Spotlights: 1 per 25 sqft
        # Cove strips: perimeter length
        # Drivers: 1 per 15 rft of LED strip
        
        spots_count = max(4, int(area_sqft / 25))
        led_strip_length = perimeter_rft
        
        return [
            QuantityMeasurement(
                item_id="spotlights_nos",
                raw_value=spots_count,
                wastage_factor=1.0,
                calculated_quantity=spots_count,
                unit="nos",
                formula_used="area / 25 sqft (min 4)"
            ),
            QuantityMeasurement(
                item_id="led_strip_rft",
                raw_value=led_strip_length,
                wastage_factor=1.1,
                calculated_quantity=led_strip_length * 1.1,
                unit="rft",
                formula_used="perimeter * 1.1"
            ),
            QuantityMeasurement(
                item_id="led_drivers_nos",
                raw_value=led_strip_length / 15,
                wastage_factor=1.0,
                calculated_quantity=int(led_strip_length / 15) + 1,
                unit="nos",
                formula_used="strip_length / 15 rft"
            )
        ]
