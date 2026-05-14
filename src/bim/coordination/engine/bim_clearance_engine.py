from typing import List, Dict, Any
from ..models.coordination_models import BIMClearanceViolation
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
