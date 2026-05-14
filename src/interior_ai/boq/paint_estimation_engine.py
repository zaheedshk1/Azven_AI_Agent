from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement
from .wastage_engine import WastageEngine

class PaintEstimationEngine:
    """
    Calculates paint, primer, and putty requirements for walls and ceilings.
    """
    
    def __init__(self):
        self.wastage_engine = WastageEngine()
    
    def estimate_paint_boq(self, surface_area_sqft: float, paint_type: str = "Premium Emulsion") -> List[QuantityMeasurement]:
        wastage = self.wastage_engine.get_wastage_factor("PAINT")
        # Heuristics for coverage (per liter for 2 coats)
        # Emulsion: 60-70 sqft per liter
        # Primer: 100 sqft per liter
        # Putty: 15-20 sqft per kg
        
        return [
            QuantityMeasurement(
                item_id="finish_paint_liters",
                raw_value=surface_area_sqft / 65,
                wastage_factor=wastage,
                calculated_quantity=(surface_area_sqft / 65) * wastage,
                unit="liters",
                formula_used=f"surface_area / 65 sqft_per_liter * {wastage}"
            ),
            QuantityMeasurement(
                item_id="wall_primer_liters",
                raw_value=surface_area_sqft / 100,
                wastage_factor=1.05,
                calculated_quantity=(surface_area_sqft / 100) * 1.05,
                unit="liters",
                formula_used="surface_area / 100 sqft_per_liter * 1.05"
            ),
            QuantityMeasurement(
                item_id="wall_putty_kg",
                raw_value=surface_area_sqft / 18,
                wastage_factor=1.15,
                calculated_quantity=(surface_area_sqft / 18) * 1.15,
                unit="kg",
                formula_used="surface_area / 18 sqft_per_kg * 1.15"
            )
        ]
