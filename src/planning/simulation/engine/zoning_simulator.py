from typing import Dict, Any, List

class ZoningSimulator:
    """
    Simulates changing floor usage, occupancy conversion, and transitions.
    """
    def simulate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        original_zoning = data.get("original_zoning", "RESIDENTIAL")
        target_zoning = data.get("target_zoning", "COMMERCIAL")
        
        # Incompatibility matrix (symbolic)
        incompatible = {
            ("RESIDENTIAL", "INDUSTRIAL"): "CRITICAL",
            ("RESIDENTIAL", "COMMERCIAL"): "MEDIUM",
            ("HOSPITAL", "COMMERCIAL"): "HIGH"
        }
        
        conflict_level = incompatible.get((original_zoning, target_zoning), "LOW")
        
        # Impact on safety requirements (COMMERCIAL needs more width than RESIDENTIAL usually)
        safety_impact = "STRICTER RULES APPLY" if target_zoning == "COMMERCIAL" else "RELAXED RULES"
        
        return {
            "zoning_transition": f"{original_zoning} -> {target_zoning}",
            "conflict_level": conflict_level,
            "safety_impact": safety_impact,
            "is_stable": conflict_level != "CRITICAL"
        }
