import math
from typing import List, Tuple, Dict, Any
from ..models.spatial_models import PolygonAnalysis

class PolygonEngine:
    """
    Computes area, perimeter, and shape complexity for symbolic polygons.
    """
    def calculate_area(self, points: List[Tuple[float, float]]) -> float:
        """Shoelace formula for polygon area."""
        if len(points) < 3: return 0.0
        area = 0.0
        for i in range(len(points)):
            j = (i + 1) % len(points)
            area += points[i][0] * points[j][1]
            area -= points[j][0] * points[i][1]
        return abs(area) / 2.0

    def calculate_perimeter(self, points: List[Tuple[float, float]]) -> float:
        if len(points) < 2: return 0.0
        perimeter = 0.0
        for i in range(len(points)):
            j = (i + 1) % len(points)
            perimeter += math.sqrt((points[i][0] - points[j][0])**2 + (points[i][1] - points[j][1])**2)
        return perimeter

    def analyze_shape(self, points: List[Tuple[float, float]]) -> PolygonAnalysis:
        if not points:
            return PolygonAnalysis(complexity_score=0, concave_points=0, min_width_mm=0, max_width_mm=0)
            
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        
        width = max_x - min_x
        height = max_y - min_y
        
        # Simple convexity check: If the polygon is not a simple rectangle, we flag complexity
        concave_count = 0 # Placeholder for a real cross-product based concave point detector
        # A real implementation would check the sign of cross products of adjacent edges
        
        return PolygonAnalysis(
            complexity_score=1.0, # Placeholder
            concave_points=concave_count,
            min_width_mm=min(width, height),
            max_width_mm=max(width, height)
        )

    def is_convex(self, points: List[Tuple[float, float]]) -> bool:
        """Determines if a polygon is convex using the cross product sign check."""
        if len(points) < 3: return True
        res = 0
        for i in range(len(points)):
            p1 = points[i]
            p2 = points[(i + 1) % len(points)]
            p3 = points[(i + 2) % len(points)]
            
            cp = (p2[0] - p1[0]) * (p3[1] - p2[1]) - (p2[1] - p1[1]) * (p3[0] - p2[0])
            if cp != 0:
                if res == 0:
                    res = 1 if cp > 0 else -1
                elif (cp > 0 and res < 0) or (cp < 0 and res > 0):
                    return False
        return True
