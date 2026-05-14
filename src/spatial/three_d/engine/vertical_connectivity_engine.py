from typing import List, Dict, Any
from ..models.three_d_models import VerticalConnection

class VerticalConnectivityEngine:
    """
    Analyzes connectivity between floors (stairs, elevators).
    """
    def analyze_connectivity(self, connections: List[Dict[str, Any]]) -> List[VerticalConnection]:
        results = []
        for c in connections:
            from_f = c.get("from_floor", 0)
            to_f = c.get("to_floor", 1)
            type_label = c.get("type", "STAIR")
            
            # Simple symbolic status logic
            status = "CONNECTED"
            if c.get("is_blocked"):
                status = "BROKEN"
            elif c.get("is_limited"):
                status = "PARTIAL"
                
            results.append(VerticalConnection(
                connection_id=c.get("id", "UNK"),
                from_floor=from_f,
                to_floor=to_f,
                type=type_label,
                status=status,
                capacity_load=c.get("capacity_load", 100.0)
            ))
        return results
