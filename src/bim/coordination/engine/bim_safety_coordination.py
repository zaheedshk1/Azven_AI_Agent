from typing import List, Dict, Any
from ..models.coordination_models import BIMSystemConflict
from src.bim.ifc.models.ifc_models import IFCEntity

class BIMAccessibilityCoordinationEngine:
    """
    Detects accessibility coordination conflicts (e.g., blocked ramps).
    """
    def coordinate_accessibility(self, entities: List[IFCEntity]) -> List[BIMSystemConflict]:
        conflicts = []
        
        # Example: Ramp blocked by structural column
        ramps = [e for e in entities if e.ifc_type == "IfcRamp"]
        columns = [e for e in entities if e.ifc_type == "IfcColumn"]
        
        for r in ramps:
            if r.properties.get("is_obstructed"):
                conflicts.append(BIMSystemConflict(
                    conflict_id=f"ACC_RAMP_{r.global_id}",
                    involved_systems=["ACCESSIBILITY", "STRUCTURAL"],
                    violation_type="BARRIER_DETECTED",
                    impact="Blocks wheelchair access route.",
                    priority="HIGH"
                ))
                
        return conflicts

class BIMFireCoordinationEngine:
    """
    Detects fire safety coordination failures (e.g., blocked exits).
    """
    def coordinate_fire_safety(self, entities: List[IFCEntity]) -> List[BIMSystemConflict]:
        conflicts = []
        
        # Example: Fire exit blocked by expansion
        exits = [e for e in entities if e.ifc_type == "IfcDoor" and e.properties.get("is_emergency_exit")]
        for x in exits:
            if x.properties.get("is_blocked"):
                conflicts.append(BIMSystemConflict(
                    conflict_id=f"FIRE_EXIT_{x.global_id}",
                    involved_systems=["FIRE_SAFETY", "ARCHITECTURE"],
                    violation_type="EGRESS_OBSTRUCTION",
                    impact="Restricts emergency evacuation capacity.",
                    priority="CRITICAL"
                ))
                
        return conflicts
