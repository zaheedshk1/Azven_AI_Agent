from typing import Dict, Any

class AccessibilitySimulator:
    """
    Evaluates lift outages, ramp failure, and rerouting impact.
    """
    def simulate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        has_lift = data.get("has_lift", True)
        lift_active = data.get("lift_active", True)
        ramp_active = data.get("ramp_active", True)
        floor_level = data.get("floor_level", 0)
        
        accessibility_status = "FULLY_ACCESSIBLE"
        if floor_level > 0 and not lift_active:
            accessibility_status = "INACCESSIBLE_UPPER_FLOORS"
            if not ramp_active:
                accessibility_status = "CRITICAL_ACCESSIBILITY_FAILURE"
        
        risk = "LOW"
        if accessibility_status != "FULLY_ACCESSIBLE":
            risk = "HIGH"
            
        return {
            "accessibility_status": accessibility_status,
            "risk_level": risk,
            "rerouting_possible": ramp_active and floor_level <= 1 # Simplified
        }
