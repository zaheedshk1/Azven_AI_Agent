from typing import List, Dict, Any
from ..models.estimation_models import QuantityMeasurement
from .wastage_engine import WastageEngine

class FurnitureQuantityEngine:
    """
    Advanced engine for calculating furniture-related quantities and material dependencies.
    """
    
    def __init__(self):
        self.wastage_engine = WastageEngine()
    
    def estimate_item_quantities(self, item_type: str, dimensions: Dict[str, float]) -> List[QuantityMeasurement]:
        """
        Estimates quantities for a specific furniture item based on type and dimensions.
        """
        item_type = item_type.upper()
        w = dimensions.get("width", 1200) / 304.8 # Convert mm to ft
        h = dimensions.get("height", 2100) / 304.8
        d = dimensions.get("depth", 600) / 304.8
        
        if "WARDROBE" in item_type:
            return self._calculate_wardrobe(w, h, d)
        elif "BED" in item_type:
            return self._calculate_bed(w, h, d)
        elif "TV_UNIT" in item_type or "TV UNIT" in item_type:
            return self._calculate_tv_unit(w, h, d)
        
        return []

    def _calculate_wardrobe(self, w: float, h: float, d: float) -> List[QuantityMeasurement]:
        front_area = w * h
        ply_wastage = self.wastage_engine.get_wastage_factor("PLYWOOD")
        lam_wastage = self.wastage_engine.get_wastage_factor("LAMINATE")
        
        return [
            QuantityMeasurement(
                item_id="wardrobe_plywood",
                raw_value=front_area * 5.5, # Heuristic for total ply area
                wastage_factor=ply_wastage,
                calculated_quantity=front_area * 5.5 * ply_wastage,
                unit="sqft",
                formula_used=f"front_area * 5.5 (box factor) * {ply_wastage}"
            ),
            QuantityMeasurement(
                item_id="wardrobe_laminate",
                raw_value=front_area * 2.2, # Internal + External
                wastage_factor=lam_wastage,
                calculated_quantity=front_area * 2.2 * lam_wastage,
                unit="sqft",
                formula_used=f"front_area * 2.2 * {lam_wastage}"
            ),
            QuantityMeasurement(
                item_id="wardrobe_edge_banding",
                raw_value=(w + h) * 10,
                calculated_quantity=(w + h) * 10,
                unit="rft",
                formula_used="(width + height) * 10"
            )
        ]

    def _calculate_bed(self, w: float, h: float, d: float) -> List[QuantityMeasurement]:
        # w and h here are likely length and width of bed
        area = w * h
        ply_wastage = self.wastage_engine.get_wastage_factor("PLYWOOD")
        lam_wastage = self.wastage_engine.get_wastage_factor("LAMINATE")
        
        return [
            QuantityMeasurement(
                item_id="bed_plywood",
                raw_value=area * 3,
                wastage_factor=ply_wastage,
                calculated_quantity=area * 3 * ply_wastage,
                unit="sqft",
                formula_used=f"bed_area * 3 * {ply_wastage}"
            ),
            QuantityMeasurement(
                item_id="bed_top_laminate",
                raw_value=area,
                wastage_factor=lam_wastage,
                calculated_quantity=area * lam_wastage,
                unit="sqft",
                formula_used=f"bed_area * {lam_wastage}"
            )
        ]

    def _calculate_tv_unit(self, w: float, h: float, d: float) -> List[QuantityMeasurement]:
        area = w * h
        ply_wastage = self.wastage_engine.get_wastage_factor("PLYWOOD")
        veneer_wastage = self.wastage_engine.get_wastage_factor("VENEER")
        
        return [
            QuantityMeasurement(
                item_id="tv_unit_plywood",
                raw_value=area * 4,
                wastage_factor=ply_wastage,
                calculated_quantity=area * 4 * ply_wastage,
                unit="sqft",
                formula_used=f"tv_area * 4 * {ply_wastage}"
            ),
            QuantityMeasurement(
                item_id="tv_unit_veneer",
                raw_value=area,
                wastage_factor=veneer_wastage,
                calculated_quantity=area * veneer_wastage,
                unit="sqft",
                formula_used=f"tv_area * {veneer_wastage}"
            )
        ]
