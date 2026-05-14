from typing import List, Tuple, Dict, Any
from ..models.spatial_models import BoundaryResult

class BoundaryEngine:
    """
    Detects wall loops, shared boundaries, and enclosure validity.
    """
    def analyze_boundary(self, room_id: str, points: List[Tuple[float, float]], adjacency_data: List[Dict[str, Any]] = None) -> BoundaryResult:
        if not points:
            return BoundaryResult(room_id=room_id, boundary_type="INVALID", wall_segments=0, shared_boundaries=[])
            
        # 1. Wall loops check: Is the first point equal to the last point?
        is_closed = len(points) > 2 and points[0] == points[-1]
        
        # 2. Open boundaries detection
        boundary_type = "LOOP" if is_closed else "OPEN"
        
        # 3. Shared walls detection (from adjacency data)
        shared = []
        if adjacency_data:
            for adj in adjacency_data:
                if adj.get("room_id") == room_id:
                    shared.extend(adj.get("shared_with", []))
                    
        return BoundaryResult(
            room_id=room_id,
            boundary_type=boundary_type,
            wall_segments=len(points) - 1 if is_closed else len(points),
            shared_boundaries=shared
        )
