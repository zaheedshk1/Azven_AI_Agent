from typing import List, Tuple, Dict, Any
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import polygonize, unary_union
from .intersection import WallIntersectionEngine
from ..core.precision import PrecisionToleranceSystem

class PolygonGenerationEngine:
    """
    Constructs closed polygons (rooms) from raw wall segment data.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)
        self.intersection = WallIntersectionEngine(tolerance_mm)

    def generate_rooms_from_walls(self, walls: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Polygon]:
        """Uses polygonization to find all possible closed rooms from wall segments."""
        # 1. Split walls at junctions to ensure clean polygonization
        split_walls = self.intersection.split_walls_at_junctions(walls)
        
        # 2. Convert to lines
        from shapely.geometry import LineString
        lines = [LineString(w) for w in split_walls]
        
        # 3. Polygonize
        result = list(polygonize(lines))
        
        return result

    def calculate_polygon_properties(self, poly: Polygon) -> Dict[str, Any]:
        """Calculates area, perimeter, and other properties for a room polygon."""
        return {
            "area_sqm": poly.area / 1000000.0,
            "perimeter_m": poly.length / 1000.0,
            "is_convex": poly.equals(poly.convex_hull),
            "bounds": poly.bounds, # (minx, miny, maxx, maxy)
            "centroid": (poly.centroid.x, poly.centroid.y)
        }
