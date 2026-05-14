from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement

class MaterialQuantityEngine:
    """
    Calculates raw material requirements and fabrication allowances.
    """
    
    def calculate_laminate_sheets(self, total_sqft: float) -> QuantityMeasurement:
        # Standard sheet is 8ft x 4ft = 32 sqft
        sheets = total_sqft / 32
        return QuantityMeasurement(
            item_id="laminate_sheets_nos",
            raw_value=sheets,
            wastage_factor=1.1,
            calculated_quantity=int(sheets * 1.1) + 1,
            unit="nos",
            formula_used="total_sqft / 32 * 1.1 (ceil)"
        )

    def calculate_plywood_sheets(self, total_sqft: float) -> QuantityMeasurement:
        sheets = total_sqft / 32
        return QuantityMeasurement(
            item_id="plywood_sheets_nos",
            raw_value=sheets,
            wastage_factor=1.15,
            calculated_quantity=int(sheets * 1.15) + 1,
            unit="nos",
            formula_used="total_sqft / 32 * 1.15 (ceil)"
        )

    def calculate_edge_banding_rolls(self, total_rft: float) -> QuantityMeasurement:
        # Standard roll is 100 meters ~= 328 rft
        rolls = total_rft / 328
        return QuantityMeasurement(
            item_id="edge_banding_rolls",
            raw_value=rolls,
            wastage_factor=1.05,
            calculated_quantity=int(rolls * 1.05) + 1,
            unit="nos",
            formula_used="total_rft / 328 * 1.05"
        )
