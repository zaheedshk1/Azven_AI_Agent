from typing import List, Dict, Any
from ..models.circulation_models import AccessibilityResult

class AccessibilityEngine:
    """
    Validates wheelchair movement continuity and obstruction detection.
    """
    def analyze_accessibility(self, path: List[str], node_data: Dict[str, Dict[str, Any]]) -> AccessibilityResult:
        interrupted_by = []
        turning_radius_compliant = True
        
        for node in path:
            data = node_data.get(node, {})
            if data.get("type") in ["STAIRS", "STEP"]:
                interrupted_by.append(data.get("type"))
            
            if data.get("turning_radius_mm", 1500) < 1500:
                turning_radius_compliant = False
                
        is_accessible = len(interrupted_by) == 0 and turning_radius_compliant
        score = 1.0 if is_accessible else (0.5 if turning_radius_compliant else 0.0)
        
        return AccessibilityResult(
            is_accessible=is_accessible,
            route_interrupted_by=list(set(interrupted_by)),
            turning_radius_compliant=turning_radius_compliant,
            accessibility_score=score
        )
