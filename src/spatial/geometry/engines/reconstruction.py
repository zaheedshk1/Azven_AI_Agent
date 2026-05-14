from typing import List, Tuple, Dict, Any
from shapely.geometry import Polygon, LineString
from .polygon import PolygonGenerationEngine
from .intersection import WallIntersectionEngine
from ..core.cleanup import GeometryCleanupEngine
from ..validation.integrity import GeometryIntegrityValidator

class RoomBoundaryReconstructionEngine:
    """
    Rebuilds room loops from discrete wall segments.
    Detects gaps and suggests closures.
    """
    def __init__(self, tolerance_mm: float = 1.0):
        self.polygon_gen = PolygonGenerationEngine(tolerance_mm)
        self.cleanup = GeometryCleanupEngine(tolerance_mm)
        self.validator = GeometryIntegrityValidator(tolerance_mm)

    def reconstruct_rooms(self, walls: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Polygon]:
        """Reconstructs rooms from a set of wall segments."""
        # 1. Cleanup walls
        clean_walls = self.cleanup.remove_duplicate_segments(walls)
        merged_walls = self.cleanup.merge_collinear_segments(clean_walls)
        
        # 2. Generate polygons
        rooms = self.polygon_gen.generate_rooms_from_walls(merged_walls)
        
        # 3. Filter invalid polygons
        valid_rooms = [r for r in rooms if self.validator.validate_room_closure(r)]
        
        return valid_rooms

    def detect_room_leaks(self, walls: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[float, float]]:
        """Identifies points where walls fail to close a room."""
        return self.validator.detect_leaks(walls)
