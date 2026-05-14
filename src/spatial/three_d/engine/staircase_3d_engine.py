from typing import List, Dict, Any
from ..models.three_d_models import StaircaseContinuity

class Staircase3DEngine:
    """
    Validates staircase vertical continuity and headroom.
    """
    def validate_continuity(self, stairs: List[Dict[str, Any]]) -> List[StaircaseContinuity]:
        results = []
        for s in stairs:
            headroom = s.get("headroom_m", 2.1)
            is_continuous = s.get("is_continuous", True)
            warnings = []
            
            if headroom < 2.1:
                warnings.append("Low headroom detected at landing")
                
            if s.get("broken_connection"):
                is_continuous = False
                warnings.append("Vertical path break detected")
                
            results.append(StaircaseContinuity(
                stair_id=s.get("id", "UNK"),
                start_floor=s.get("start_floor", 0),
                end_floor=s.get("end_floor", 1),
                headroom_clearance_m=float(headroom),
                is_continuous=is_continuous,
                warnings=warnings
            ))
        return results
