from typing import List, Tuple
from shapely.geometry import Polygon, LineString
from ..core.precision import PrecisionToleranceSystem

class GeometryIntegrityValidator:
    """
    Validates the geometric integrity of architectural spaces.
    Ensures rooms are closed, walls are properly connected, and no gaps exist.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)

    def is_closed_loop(self, points: List[Tuple[float, float]]) -> bool:
        """Checks if a sequence of points forms a closed loop."""
        if len(points) < 3: return False
        return self.precision.are_points_equal(points[0], points[-1])

    def validate_room_closure(self, polygon: Polygon) -> bool:
        """Validates that a room polygon is technically closed and valid."""
        return polygon.is_valid and not polygon.is_empty and polygon.area > 0

    def detect_leaks(self, wall_segments: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[float, float]]:
        """Identifies points where walls fail to meet, potentially causing 'leaks' in room detection."""
        # Find all endpoints
        endpoints = []
        for p1, p2 in wall_segments:
            endpoints.append(p1)
            endpoints.append(p2)
            
        # A leak occurs at an endpoint that is not shared with any other wall segment
        leaks = []
        for p in endpoints:
            count = sum(1 for ep in endpoints if self.precision.are_points_equal(p, ep))
            if count == 1:
                leaks.append(p)
                
        # Remove duplicates from leaks
        unique_leaks = []
        for p in leaks:
            if not any(self.precision.are_points_equal(p, ul) for ul in unique_leaks):
                unique_leaks.append(p)
                
        return unique_leaks
