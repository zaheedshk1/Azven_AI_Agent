from typing import List, Dict, Any
from ..models.three_d_models import HeightProfile

class ElevationEngine:
    """
    Analyzes elevation and height profiles.
    """
    def generate_profiles(self, elements: List[Dict[str, Any]]) -> List[HeightProfile]:
        profiles = []
        for e in elements:
            base = e.get("base_elevation_m", 0.0)
            height = e.get("height_m", 3.0)
            profiles.append(HeightProfile(
                element_id=e.get("id", "UNK"),
                base_elevation_m=float(base),
                ceiling_height_m=float(height),
                top_elevation_m=float(base + height),
                clearance_m=float(height - 0.2) # Symbolic deduction for slabs/beams
            ))
        return profiles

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
