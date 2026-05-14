from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement
from .wastage_engine import WastageEngine

class FlooringQuantityEngine:
    """
    Calculates flooring, skirting, and grout requirements.
    """
    
    def __init__(self):
        self.wastage_engine = WastageEngine()
    
    def estimate_flooring_boq(self, area_sqft: float, perimeter_rft: float, material_type: str = "Tile") -> List[QuantityMeasurement]:
        wastage = self.wastage_engine.get_wastage_factor(material_type.upper())
            
        return [
            QuantityMeasurement(
                item_id="flooring_main_area",
                raw_value=area_sqft,
                wastage_factor=wastage,
                calculated_quantity=area_sqft * wastage,
                unit="sqft",
                formula_used=f"area * {wastage} (wastage for {material_type})"
            ),
            QuantityMeasurement(
                item_id="skirting_rft",
                raw_value=perimeter_rft,
                wastage_factor=1.05,
                calculated_quantity=perimeter_rft * 1.05,
                unit="rft",
                formula_used="perimeter * 1.05"
            )
        ]
