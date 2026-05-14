from typing import List, Dict, Any, Tuple
from shapely.geometry import shape, mapping
from .precision import PrecisionToleranceSystem

class GeometryNormalizationEngine:
    """
    Standardizes geometry representations and coordinate systems.
    Ensures all geometry is in mm and uses consistent origin.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)

    def normalize_element(self, element: Dict[str, Any], scale: float = 1.0, offset: Tuple[float, float] = (0, 0)) -> Dict[str, Any]:
        """Normalizes an architectural element's geometry."""
        geom = element.get("geometry")
        if not geom: return element
        
        # If it's symbolic list of points
        if isinstance(geom, list):
            element["geometry"] = [(p[0] * scale + offset[0], p[1] * scale + offset[1]) for p in geom]
        
        return element

    def standardize_coordinates(self, points: List[Tuple[float, float]]) -> List[Tuple[float, float]]:
        """Ensures points are rounded to precision and ordered consistently."""
        return [self.precision.round_point(p) for p in points]
