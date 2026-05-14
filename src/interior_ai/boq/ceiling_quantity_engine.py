from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement
from .wastage_engine import WastageEngine

class CeilingQuantityEngine:
    """
    Estimates false ceiling quantities including gypsum, channels, and cove details.
    """
    
    def __init__(self):
        self.wastage_engine = WastageEngine()
    
    def estimate_ceiling_boq(self, area_sqft: float, perimeter_rft: float, has_cove: bool = True) -> List[QuantityMeasurement]:
        gypsum_wastage = self.wastage_engine.get_wastage_factor("GYPSUM")
        
        measurements = [
            QuantityMeasurement(
                item_id="gypsum_board_area",
                raw_value=area_sqft,
                wastage_factor=gypsum_wastage,
                calculated_quantity=area_sqft * gypsum_wastage,
                unit="sqft",
                formula_used=f"area_sqft * {gypsum_wastage} (wastage)"
            ),
            QuantityMeasurement(
                item_id="main_channel_rft",
                raw_value=area_sqft * 0.8,
                wastage_factor=1.1,
                calculated_quantity=area_sqft * 0.8 * 1.1,
                unit="rft",
                formula_used="area * 0.8 * 1.1"
            ),
            QuantityMeasurement(
                item_id="perimeter_channel_rft",
                raw_value=perimeter_rft,
                wastage_factor=1.05,
                calculated_quantity=perimeter_rft * 1.05,
                unit="rft",
                formula_used="perimeter * 1.05"
            )
        ]
        
        if has_cove:
            measurements.append(QuantityMeasurement(
                item_id="cove_patti_rft",
                raw_value=perimeter_rft, # Simplified: assuming cove along perimeter
                wastage_factor=1.1,
                calculated_quantity=perimeter_rft * 1.1,
                unit="rft",
                formula_used="perimeter * 1.1"
            ))
            
        return measurements
