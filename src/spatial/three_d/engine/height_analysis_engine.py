from typing import List, Dict, Any
from ..models.three_d_models import HeightProfile

class HeightAnalysisEngine:
    """
    Validates minimum room heights against NBC/standards.
    """
    def validate_heights(self, profiles: List[HeightProfile]) -> List[Dict[str, Any]]:
        results = []
        for p in profiles:
            min_req = 2.4 # Default NBC for habitable rooms
            if p.ceiling_height_m < min_req:
                results.append({
                    "element_id": p.element_id,
                    "violation": "INSUFFICIENT_ROOM_HEIGHT",
                    "actual": p.ceiling_height_m,
                    "required": min_req,
                    "recommendation": f"Increase height to {min_req}m+"
                })
        return results
