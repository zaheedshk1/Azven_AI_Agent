from typing import List, Dict, Any
from ..models.constraint_models import ClearanceViolation

class ClearanceEngine:
    """
    Validates minimum movement and functional gaps.
    """
    def check_clearances(self, elements: List[Dict[str, Any]]) -> List[ClearanceViolation]:
        violations = []
        # Symbolic clearance check: If an element is near another, check if gap >= required
        # Data format: [{"id": "TABLE_1", "near": "EXIT_PATH", "gap_mm": 500, "req_mm": 900}]
        for e in elements:
            gap = e.get("gap_mm")
            req = e.get("req_mm", 900)
            if gap is not None and gap < req:
                violations.append(ClearanceViolation(
                    element_id=e["id"],
                    required_clearance_mm=float(req),
                    actual_clearance_mm=float(gap),
                    message=f"Insufficient clearance for {e['id']}: {gap}mm < {req}mm required."
                ))
        return violations
