from typing import List, Dict, Any, Tuple
from shapely.geometry import LineString, Point, Polygon
from ..core.precision import PrecisionToleranceSystem

class OpeningDetectionEngine:
    """
    Identifies doors, windows, and openings within wall geometry.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)

    def detect_openings_in_walls(self, walls: List[Tuple[Tuple[float, float], Tuple[float, float]]], 
                                 potential_openings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Associates openings with specific wall segments."""
        results = []
        for opening in potential_openings:
            geom = opening.get("geometry")
            if not geom: continue
            
            op_shape = LineString(geom) if len(geom) > 1 else Point(geom[0])
            
            # Find the closest wall
            best_wall = None
            min_dist = float('inf')
            
            for wall in walls:
                wall_line = LineString(wall)
                dist = op_shape.distance(wall_line)
                
                if dist < min_dist:
                    min_dist = dist
                    best_wall = wall
            
            if best_wall and min_dist < self.precision.tolerance * 5:
                results.append({
                    "opening_id": opening.get("id"),
                    "type": opening.get("type", "DOOR"),
                    "wall": best_wall,
                    "distance_to_wall": min_dist,
                    "geometry": op_shape
                })
        return results
