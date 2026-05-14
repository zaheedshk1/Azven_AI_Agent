from typing import List, Dict, Any
from ..models.cognitive_models import BIMOperationalConflict

class BIMOperationalReasoner:
    """
    Analyzes building maintainability and operational conflicts.
    """
    def evaluate_operations(self, context: Dict[str, Any]) -> List[BIMOperationalConflict]:
        conflicts = []
        violations = context.get("violations", [])
        
        for v in violations:
            v_upper = v.upper()
            if "STACK" in v_upper and "ALIGNMENT" in v_upper:
                conflicts.append(BIMOperationalConflict(
                    conflict_type="PLUMBING_STACK_DISCONTINUITY",
                    involved_systems=["PLUMBING", "STRUCTURE"],
                    operational_impact="Inefficient routing increases maintenance difficulty.",
                    mitigation="Align wet-area stacks vertically across all floors."
                ))
            if "CLEARANCE" in v_upper and "MEP" in v_upper:
                conflicts.append(BIMOperationalConflict(
                    conflict_type="SERVICE_ACCESS_RESTRICTION",
                    involved_systems=["MEP", "ARCHITECTURE"],
                    operational_impact="Restricted access for utility maintenance.",
                    mitigation="Provide minimum 600mm clear access around all plant equipment."
                ))
            if "PUBLIC" in v_upper and "RESIDENTIAL" in v_upper:
                conflicts.append(BIMOperationalConflict(
                    conflict_type="ZONING_INCOMPATIBILITY",
                    involved_systems=["ARCHITECTURE", "OPERATIONS"],
                    operational_impact="Noise transfer and privacy disruption.",
                    mitigation="Apply acoustic insulation or buffer zones between incompatible occupancy zones."
                ))

        return conflicts
