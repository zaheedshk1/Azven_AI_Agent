from typing import List, Dict, Any
from ..models.mep_models import ServiceClash

class ClashDetectionEngine:
    """
    Symbolic service clash detection.
    HVAC vs Structural, Plumbing vs Circulation, etc.
    """
    def analyze(self, data: Dict[str, Any]) -> List[ServiceClash]:
        # data: {"clash_reports": [{"service_a": "HVAC", "service_b": "BEAM", "location": "C1", "type": "HARD"}]}
        clash_reports = data.get("clash_reports", [])
        clashes = []
        
        for report in clash_reports:
            clashes.append(ServiceClash(
                service_a=report["service_a"],
                service_b=report["service_b"],
                location_tag=report["location"],
                clash_type=report["type"]
            ))
            
        # Symbolic reasoning: Infer clashes from adjacency
        # e.g., if HVAC duct is in a Corridor zone with low ceiling height
        if data.get("corridor_height", 0) < 2400 and data.get("has_large_hvac_duct", False):
            clashes.append(ServiceClash(
                service_a="HVAC_DUCT",
                service_b="CEILING_CLEARANCE",
                location_tag="CORRIDOR",
                clash_type="SOFT"
            ))

        return clashes
