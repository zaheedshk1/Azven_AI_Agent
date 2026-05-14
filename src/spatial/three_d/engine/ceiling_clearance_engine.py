from typing import List, Dict, Any
from ..models.three_d_models import ClearanceReport

class CeilingClearanceEngine:
    """
    Detects insufficient headroom and ceiling obstructions.
    """
    def check_clearance(self, elements: List[Dict[str, Any]]) -> List[ClearanceReport]:
        reports = []
        for e in elements:
            type_label = e.get("type", "ROOM")
            actual = e.get("height_m", 2.4)
            required = 2.1 # Minimum for non-habitable/stairs in some codes
            
            if type_label == "STAIR":
                required = 2.1 # NBC 2016 Headroom requirement
            elif type_label == "TOILET":
                required = 2.1
            
            status = "PASS" if actual >= required else "FAIL"
            risk = "NONE" if status == "PASS" else ("CRITICAL" if actual < 1.9 else "HIGH")
            
            if status == "FAIL":
                reports.append(ClearanceReport(
                    element_id=e.get("id", "UNK"),
                    type="HEADROOM" if type_label == "STAIR" else "CEILING",
                    required_m=float(required),
                    actual_m=float(actual),
                    status=status,
                    safety_risk=risk
                ))
        return reports
