from typing import List, Dict, Any
from .quantity_estimator import QuantityEstimator
from ..models.estimation_models import MaterialTakeoffReport, QuantityMeasurement

class MaterialTakeoffEngine:
    """
    Extracts quantities from room geometry and layout data.
    """
    
    def __init__(self):
        self.estimator = QuantityEstimator()

    def generate_room_takeoff(self, room_id: str, area_sqft: float, perimeter_ft: float, wall_height_ft: float = 10.0) -> MaterialTakeoffReport:
        measurements = []
        
        # Flooring
        measurements.append(self.estimator.estimate_flooring_quantities(area_sqft))
        
        # Walls (Painting)
        wall_area = perimeter_ft * wall_height_ft
        measurements.append(QuantityMeasurement(
            item_id="wall_paint",
            raw_value=wall_area,
            wastage_factor=1.1,
            calculated_quantity=wall_area * 1.1,
            unit="sqft",
            formula_used="perimeter * wall_height * 1.1"
        ))
        
        # Ceiling
        measurements.extend(self.estimator.estimate_ceiling_quantities(area_sqft, perimeter_ft))
        
        return MaterialTakeoffReport(
            room_id=room_id,
            measurements=measurements,
            total_area_sqft=area_sqft,
            perimeter_rft=perimeter_ft
        )

    def extract_furniture_quantities(self, items: List[Dict[str, Any]]) -> List[QuantityMeasurement]:
        furniture_measurements = []
        for item in items:
            if item.get("category") == "STORAGE" or "WARDROBE" in item.get("type", "").upper():
                # Assuming dimensions are provided in metadata or dimensions
                dim = item.get("dimensions", {})
                w = dim.get("width", 4.0)
                h = dim.get("height", 7.0)
                furniture_measurements.extend(self.estimator.estimate_wardrobe_quantities(w, h))
        return furniture_measurements
