from typing import List, Dict, Any
from ..models.constraint_models import SpatialConflict

class OverlapEngine:
    """
    Checks for geometric overlaps between rooms or furniture.
    """
    def check_overlaps(self, elements: List[Dict[str, Any]]) -> List[SpatialConflict]:
        conflicts = []
        # Symbolic overlap check: Based on Bounding Box (BB) coords if available
        # Data format: [{"id": "R1", "bb": {"x1": 0, "y1": 0, "x2": 4000, "y2": 3000}}]
        for i in range(len(elements)):
            for j in range(i + 1, len(elements)):
                e1, e2 = elements[i], elements[j]
                bb1, bb2 = e1.get("bb"), e2.get("bb")
                if not bb1 or not bb2: continue
                
                # AABB collision detection
                overlap = not (bb1["x2"] <= bb2["x1"] or 
                              bb1["x1"] >= bb2["x2"] or 
                              bb1["y2"] <= bb2["y1"] or 
                              bb1["y1"] >= bb2["y2"])
                
                if overlap:
                    conflicts.append(SpatialConflict(
                        conflict_id=f"OVERLAP_{e1['id']}_{e2['id']}",
                        type="OVERLAP",
                        involved_elements=[e1['id'], e2['id']],
                        description=f"Physical overlap detected between {e1['id']} and {e2['id']}.",
                        severity="HIGH"
                    ))
        return conflicts
