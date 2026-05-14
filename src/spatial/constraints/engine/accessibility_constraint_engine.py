from typing import List, Dict, Any
from ..models.constraint_models import AccessibilityConflict

class AccessibilityConstraintEngine:
    """
    Validates accessibility requirements (e.g., turning radius).
    """
    def check_accessibility(self, elements: List[Dict[str, Any]]) -> List[AccessibilityConflict]:
        conflicts = []
        for e in elements:
            if e.get("type") == "ACCESSIBLE_TOILET":
                radius = e.get("turning_radius_mm", 0)
                if radius < 1500:
                    conflicts.append(AccessibilityConflict(
                        route_id=e["id"],
                        violation="TURNING_RADIUS",
                        impact=f"Required 1500mm radius not met (Actual: {radius}mm)."
                    ))
        return conflicts
