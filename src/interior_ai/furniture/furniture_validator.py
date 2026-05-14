from typing import List, Dict, Any
from ..models.furniture_models import FurnitureItem, FurnitureClearanceViolation, FurnitureValidationReport
from .clearance_engine import ClearanceEngine
from shapely.geometry import Polygon

class FurnitureValidator:
    """
    Validates a complete furniture layout for collisions and clearance issues.
    """
    
    def __init__(self):
        self.clearance_engine = ClearanceEngine()

    def validate_layout(self, session_id: str, items: List[FurnitureItem], room_polygon: Polygon) -> FurnitureValidationReport:
        violations = []
        item_polys = []
        
        # 1. Individual item boundary check
        for item in items:
            poly = self.clearance_engine.calculate_furniture_polygon(item.position, item.dimensions)
            item_polys.append((item.item_id, poly))
            
            if self.clearance_engine.check_boundary_collision(poly, room_polygon):
                violations.append(FurnitureClearanceViolation(
                    item_id=item.item_id,
                    violation_type="BOUNDARY_COLLISION",
                    severity="HIGH",
                    message=f"{item.type} is outside room boundaries",
                    affected_area={"bounds": list(poly.bounds)}
                ))

        # 2. Item-to-item collision check
        for i in range(len(item_polys)):
            id1, poly1 = item_polys[i]
            for j in range(i + 1, len(item_polys)):
                id2, poly2 = item_polys[j]
                if self.clearance_engine.detect_collision(poly1, poly2):
                    violations.append(FurnitureClearanceViolation(
                        item_id=id1,
                        violation_type="FURNITURE_COLLISION",
                        severity="CRITICAL",
                        message=f"Collision detected between {id1} and {id2}",
                        affected_area={"bounds": list(poly1.intersection(poly2).bounds)}
                    ))

        # 3. Clearance violation check
        for item in items:
            clearance_poly = self.clearance_engine.calculate_clearance_polygon(item.position, item.dimensions)
            # Check if clearance overlaps other furniture
            for other_id, other_poly in item_polys:
                if item.item_id == other_id: continue
                if clearance_poly.intersects(other_poly):
                    violations.append(FurnitureClearanceViolation(
                        item_id=item.item_id,
                        violation_type="CLEARANCE_VIOLATION",
                        severity="MEDIUM",
                        message=f"Clearance zone for {item.item_id} blocked by {other_id}",
                        affected_area={"bounds": list(clearance_poly.intersection(other_poly).bounds)}
                    ))

        usability_score = self._calculate_score(len(violations), len(items))
        
        return FurnitureValidationReport(
            session_id=session_id,
            violations=violations,
            usability_score=usability_score
        )

    def _calculate_score(self, violation_count: int, item_count: int) -> float:
        if item_count == 0: return 100.0
        base = 100.0
        penalty = (violation_count / item_count) * 50
        return max(0.0, base - penalty)
