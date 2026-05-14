from typing import List, Tuple
from shapely.geometry import LineString, Point
from .precision import PrecisionToleranceSystem

class GeometryCleanupEngine:
    """
    Cleans up raw geometry data: rounds coordinates, removes duplicates, merges collinear segments.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.precision = PrecisionToleranceSystem(tolerance_mm)

    def cleanup_points(self, points: List[Tuple[float, float]]) -> List[Tuple[float, float]]:
        """Rounds points and removes consecutive duplicates."""
        if not points: return []
        
        cleaned = [self.precision.round_point(points[0])]
        for p in points[1:]:
            rounded = self.precision.round_point(p)
            if not self.precision.are_points_equal(rounded, cleaned[-1]):
                cleaned.append(rounded)
        
        # Check if last and first are same (loop)
        if len(cleaned) > 1 and self.precision.are_points_equal(cleaned[0], cleaned[-1]):
            cleaned.pop()
            
        return cleaned

    def remove_duplicate_segments(self, segments: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[Tuple[float, float], Tuple[float, float]]]:
        """Removes redundant line segments."""
        unique_segments = []
        seen = set()
        
        for p1, p2 in segments:
            rp1 = self.precision.round_point(p1)
            rp2 = self.precision.round_point(p2)
            
            # Sort to handle same segment in different directions
            seg = tuple(sorted([rp1, rp2]))
            if seg not in seen and not self.precision.are_points_equal(rp1, rp2):
                unique_segments.append((rp1, rp2))
                seen.add(seg)
                
        return unique_segments

    def merge_collinear_segments(self, segments: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[Tuple[float, float], Tuple[float, float]]]:
        """Merges collinear and touching line segments into longer segments."""
        # This is a complex operation, for now we do a simple merge for segments sharing an endpoint and having same slope
        # A more robust version would use a graph-based approach or Shapely's linemerge
        if not segments: return []
        
        # Simplified implementation for Phase 22
        # We'll use Shapely's unary_union and linemerge for better results
        lines = [LineString([p1, p2]) for p1, p2 in segments]
        merged = []
        
        # Using Shapely to simplify geometry
        from shapely.ops import linemerge, unary_union
        try:
            union = unary_union(lines)
            merged_lines = linemerge(union)
            
            if isinstance(merged_lines, LineString):
                merged.append(list(merged_lines.coords))
            else:
                for line in merged_lines.geoms:
                    merged.append(list(line.coords))
        except Exception:
            # Fallback to original segments if merge fails
            return segments
            
        result = []
        for coords in merged:
            for i in range(len(coords) - 1):
                result.append((coords[i], coords[i+1]))
        return result
