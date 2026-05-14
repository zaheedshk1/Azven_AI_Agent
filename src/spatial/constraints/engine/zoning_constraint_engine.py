from typing import List, Dict, Any
from ..models.constraint_models import ZoningConflict

class ZoningConstraintEngine:
    """
    Detects functional zoning and adjacency violations.
    """
    def check_zoning(self, relationships: List[Dict[str, Any]]) -> List[ZoningConflict]:
        conflicts = []
        # Symbolic zoning check: If a room of type A is adjacent to type B, and it's a conflict
        # Data format: [{"room_a": "BEDROOM", "room_b": "KITCHEN", "relation": "DIRECT_OPENING"}]
        for rel in relationships:
            type_a = rel.get("type_a")
            type_b = rel.get("type_b")
            relation = rel.get("relation")
            
            if type_a == "BEDROOM" and type_b == "KITCHEN" and relation == "DIRECT_OPENING":
                conflicts.append(ZoningConflict(
                    zone_a=type_a,
                    zone_b=type_b,
                    violation_type="PRIVACY_HYGIENE_VIOLATION",
                    impact="Potential privacy disruption and hygiene risks."
                ))
        return conflicts
