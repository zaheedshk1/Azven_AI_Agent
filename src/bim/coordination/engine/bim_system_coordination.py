from typing import List, Dict, Any
from ..models.coordination_models import BIMClash, BIMSystemConflict
from src.bim.ifc.models.ifc_models import IFCEntity

class BIMMEPCoordinationEngine:
    """
    Coordinates MEP systems (HVAC, Plumbing, Electrical).
    """
    def coordinate_mep(self, entities: List[IFCEntity]) -> List[BIMSystemConflict]:
        conflicts = []
        
        # Example: Electrical routing through wet zones
        electrical = [e for e in entities if e.ifc_type == "IfcElectricAppliance"]
        plumbing = [e for e in entities if e.ifc_type == "IfcFlowTerminal" and "PLUMBING" in (e.name or "").upper()]
        
        for e in electrical:
            if e.properties.get("is_in_wet_zone"):
                conflicts.append(BIMSystemConflict(
                    conflict_id=f"MEP_WET_{e.global_id}",
                    involved_systems=["ELECTRICAL", "PLUMBING"],
                    violation_type="UNSAFE_ROUTING",
                    impact="Potential safety risk due to proximity to water systems.",
                    priority="HIGH"
                ))
                
        return conflicts

class BIMStructuralCoordinationEngine:
    """
    Coordinates Architecture vs Structural systems.
    """
    def coordinate_structural(self, entities: List[IFCEntity]) -> List[BIMClash]:
        conflicts = []
        
        # Example: Column blocking corridor
        columns = [e for e in entities if e.ifc_type == "IfcColumn"]
        for c in columns:
            if c.properties.get("is_blocking_corridor"):
                conflicts.append(BIMClash(
                    clash_id=f"STRUCT_CIRC_{c.global_id}",
                    type="FUNCTIONAL_CLASH",
                    elements=[c.global_id],
                    systems=["STRUCTURAL", "ARCHITECTURE"],
                    severity="HIGH",
                    description=f"Column {c.global_id} obstructs the corridor width.",
                    recommendation="Reposition column or widen corridor to maintain accessibility."
                ))
                
        return conflicts
