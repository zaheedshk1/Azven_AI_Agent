from typing import List, Dict, Any
from ..models.constraint_models import ConstraintResolution, SpatialConflict, ClearanceViolation

class ConstraintResolver:
    """
    Generates corrections and suggestions for spatial conflicts.
    """
    def resolve(self, conflicts: List[SpatialConflict], clearances: List[ClearanceViolation]) -> List[ConstraintResolution]:
        resolutions = []
        
        for c in conflicts:
            if c.type == "OVERLAP":
                resolutions.append(ConstraintResolution(
                    conflict_id=c.conflict_id,
                    recommendation=f"Reposition {c.involved_elements[1]} to eliminate overlap with {c.involved_elements[0]}.",
                    action="SHIFT",
                    parameters={"axis": "x", "delta_mm": 500},
                    priority=c.severity
                ))
                
        for v in clearances:
            resolutions.append(ConstraintResolution(
                conflict_id=f"CLEARANCE_{v.element_id}",
                recommendation=f"Increase gap for {v.element_id} to at least {v.required_clearance_mm}mm.",
                action="RESIZE",
                parameters={"target_gap_mm": v.required_clearance_mm},
                priority="HIGH"
            ))
            
        return resolutions
