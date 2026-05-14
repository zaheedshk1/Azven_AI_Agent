from typing import List, Dict, Any
from ..models.coordination_models import BIMClearanceViolation, BIMSystemConflict
from src.bim.ifc.models.ifc_models import IFCEntity

class BIMClearanceEngine:
    """
    Validates physical clearances between building systems (e.g., HVAC vs Ceiling).
    """
    def check_clearances(self, entities: List[IFCEntity]) -> List[BIMClearanceViolation]:
        violations = []
        
        # Example: Insufficient ceiling clearance for HVAC
        ducts = [e for e in entities if e.ifc_type == "IfcDuctSegment"]
        for d in ducts:
            actual = d.properties.get("ceiling_clearance_mm", 400)
            required = 500
            if actual < required:
                violations.append(BIMClearanceViolation(
                    element_id=d.global_id,
                    required_clearance_mm=float(required),
                    actual_clearance_mm=float(actual),
                    message=f"Insufficient ceiling clearance for duct {d.global_id}: {actual}mm < {required}mm."
                ))
                
        return violations

class BIMSystemConflictEngine:
    """
    Detects higher-level inter-system logic conflicts.
    """
    def analyze_system_conflicts(self, entities: List[IFCEntity]) -> List[BIMSystemConflict]:
        conflicts = []
        
        # Example: Electrical room expansion blocking egress (Functional conflict)
        # (Symbolic representation)
        if any(e.properties.get("is_blocking_egress") for e in entities if e.ifc_type == "IfcElectricAppliance"):
             conflicts.append(BIMSystemConflict(
                conflict_id="SYS_FIRE_ELEC_01",
                involved_systems=["ELECTRICAL", "FIRE_SAFETY"],
                violation_type="EGRESS_PATH_CONFLICT",
                impact="Electrical equipment encroaches on primary evacuation path.",
                priority="CRITICAL"
            ))
            
        return conflicts
