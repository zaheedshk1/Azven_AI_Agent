from typing import List, Dict, Any
from ..models.three_d_models import SpatialProjectionResult

class SpatialProjectionEngine:
    """
    Converts 2D boundaries to symbolic spatial volumes.
    """
    def project_volumes(self, elements: List[Dict[str, Any]]) -> List[SpatialProjectionResult]:
        results = []
        for e in elements:
            e_id = e.get("id", "UNK")
            type_label = e.get("type", "ROOM")
            
            # Symbolic projection logic
            vol_type = "BOX"
            if "COLUMN" in type_label:
                vol_type = "CYLINDER"
            elif "IRREGULAR" in type_label:
                vol_type = "IRREGULAR"
                
            area = e.get("area_sqm", 10.0)
            height = e.get("height_m", 3.0)
            
            results.append(SpatialProjectionResult(
                element_id=e_id,
                symbolic_volume_type=vol_type,
                dimensions_m={"area": float(area), "height": float(height)}
            ))
        return results
