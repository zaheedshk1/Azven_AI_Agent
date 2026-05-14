from typing import List, Dict, Any
from ..models.three_d_models import FloorStackModel

class FloorStackEngine:
    """
    Analyzes room stacking and wet-area alignment across floors.
    """
    def analyze_stacks(self, floors: List[Dict[str, Any]]) -> List[FloorStackModel]:
        results = []
        for f in floors:
            f_idx = f.get("floor_index", 0)
            elevation = f.get("elevation_m", 0.0)
            height = f.get("height_m", 3.0)
            
            # Symbolic alignment check
            aligned = f.get("aligned_rooms", [])
            misaligned = f.get("misaligned_wet_areas", [])
            
            results.append(FloorStackModel(
                floor_index=f_idx,
                elevation_m=float(elevation),
                height_m=float(height),
                aligned_rooms=aligned,
                misaligned_wet_areas=misaligned
            ))
        return results
