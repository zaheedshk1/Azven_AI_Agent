from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement

class QuantityEstimator:
    """
    Symbolic quantity estimation engine for interior items.
    """
    
    def estimate_wardrobe_quantities(self, width_ft: float, height_ft: float, depth_ft: float = 2.0) -> List[QuantityMeasurement]:
        front_area = width_ft * height_ft
        measurements = [
            QuantityMeasurement(
                item_id="wardrobe_carcass",
                raw_value=front_area * 4.5, # Heuristic for carcass area
                wastage_factor=1.1,
                calculated_quantity=front_area * 4.5 * 1.1,
                unit="sqft",
                formula_used="front_area * 4.5 * 1.1"
            ),
            QuantityMeasurement(
                item_id="wardrobe_shutters",
                raw_value=front_area,
                wastage_factor=1.05,
                calculated_quantity=front_area * 1.05,
                unit="sqft",
                formula_used="front_area * 1.05"
            ),
            QuantityMeasurement(
                item_id="wardrobe_hardware",
                raw_value=max(2.0, width_ft // 1.5), # nos of hinges/handles
                wastage_factor=1.0,
                calculated_quantity=max(2.0, width_ft // 1.5),
                unit="nos",
                formula_used="max(2.0, width_ft // 1.5)"
            )
        ]
        return measurements

    def estimate_ceiling_quantities(self, area_sqft: float, perimeter_rft: float) -> List[QuantityMeasurement]:
        measurements = [
            QuantityMeasurement(
                item_id="gypsum_board",
                raw_value=area_sqft,
                wastage_factor=1.15,
                calculated_quantity=area_sqft * 1.15,
                unit="sqft",
                formula_used="area_sqft * 1.15"
            ),
            QuantityMeasurement(
                item_id="ceiling_channels",
                raw_value=perimeter_rft * 1.5, # Heuristic
                wastage_factor=1.1,
                calculated_quantity=perimeter_rft * 1.5 * 1.1,
                unit="rft",
                formula_used="perimeter_rft * 1.5 * 1.1"
            )
        ]
        return measurements

    def estimate_flooring_quantities(self, area_sqft: float) -> QuantityMeasurement:
        return QuantityMeasurement(
            item_id="flooring_material",
            raw_value=area_sqft,
            wastage_factor=1.08,
            calculated_quantity=area_sqft * 1.08,
            unit="sqft",
            formula_used="area_sqft * 1.08"
        )
