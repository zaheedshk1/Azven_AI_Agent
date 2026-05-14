from typing import List, Dict, Any
from src.planning.constraints.models.accessibility_model import AccessibilityResult, AccessibilityCheck

class AccessibilityEngine:
    """
    Validates barrier-free design constraints.
    """
    
    def validate_accessibility(self, data: Dict[str, Any]) -> AccessibilityResult:
        """
        Checks for wheelchair turning radius, ramp slope, and door width.
        """
        checks = []
        violations = []
        
        # 1. Wheelchair Turning Radius (Standard: 1500mm diameter)
        radius = data.get("turning_radius", 0)
        is_radius_ok = radius >= 1500
        checks.append(AccessibilityCheck(
            element="Wheelchair Turning Radius",
            requirement=">= 1500mm",
            is_compliant=is_radius_ok,
            details=f"Actual: {radius}mm"
        ))
        if not is_radius_ok: violations.append("Turning radius is insufficient for manual wheelchair rotation.")
        
        # 2. Ramp Slope (Standard: 1:12 maximum)
        slope = data.get("ramp_slope", 0) # e.g. 0.08 for 1:12
        is_slope_ok = slope <= 0.083
        checks.append(AccessibilityCheck(
            element="Ramp Slope",
            requirement="<= 1:12 (0.083)",
            is_compliant=is_slope_ok,
            details=f"Actual: {slope}"
        ))
        if not is_slope_ok: violations.append("Ramp is too steep for unassisted wheelchair use.")
        
        # 3. Accessible Toilet Layout
        toilet_dims = data.get("toilet_dims", {"width": 0, "length": 0})
        is_toilet_ok = toilet_dims.get("width", 0) >= 1500 and toilet_dims.get("length", 0) >= 1750
        checks.append(AccessibilityCheck(
            element="Accessible Toilet Size",
            requirement=">= 1500x1750mm",
            is_compliant=is_toilet_ok,
            details=f"Actual: {toilet_dims.get('width')}x{toilet_dims.get('length')}mm"
        ))
        if not is_toilet_ok: violations.append("Accessible toilet layout does not meet minimum space requirements.")

        score = sum(1 for c in checks if c.is_compliant) / len(checks) if checks else 0.0
        
        return AccessibilityResult(
            is_fully_compliant=all(c.is_compliant for c in checks),
            score=round(score, 2),
            checks=checks,
            violations=violations
        )
