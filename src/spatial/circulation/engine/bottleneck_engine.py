from typing import List, Dict, Any
from ..models.circulation_models import BottleneckWarning

class BottleneckEngine:
    """
    Detects narrow circulation zones and single-point failures.
    """
    def detect_bottlenecks(self, node_data: Dict[str, Dict[str, Any]]) -> List[BottleneckWarning]:
        warnings = []
        for node_id, data in node_data.items():
            width = data.get("width_mm", 1200)
            if width < 1000:
                warnings.append(BottleneckWarning(
                    location_node=node_id,
                    constriction_mm=width,
                    risk_level="HIGH" if width < 900 else "MEDIUM",
                    message=f"Corridor constriction at {node_id}: {width}mm is below standard 1200mm."
                ))
        return warnings
