from typing import List, Dict, Any

class BIMSystemReasoner:
    """
    Reasons about building systems as holistic architectural entities.
    """
    def reason_systems(self, systems: List[str]) -> Dict[str, Any]:
        result = {
            "primary_systems": systems,
            "complexity_level": "LOW",
            "coordination_required": False
        }
        
        if len(systems) > 3:
            result["complexity_level"] = "HIGH"
            result["coordination_required"] = True
            
        if "MEP" in systems and "STRUCTURE" in systems:
            result["critical_coordination"] = "MEP-Structural Alignment"
            
        return result
