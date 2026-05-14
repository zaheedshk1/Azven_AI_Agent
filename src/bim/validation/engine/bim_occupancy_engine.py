from typing import List, Dict, Any
from ..models.validation_models import BIMRuleViolation, BIMOccupancyResult
from src.bim.semantic.models.semantic_models import SemanticSpace, SemanticDoor

class BIMOccupancyEngine:
    """
    Calculates occupant load and validates exit capacity adequacy in BIM.
    """
    def validate_occupancy(self, 
                           spaces: List[SemanticSpace], 
                           doors: List[SemanticDoor],
                           occupancy_type: str = "RESIDENTIAL") -> BIMOccupancyResult:
        violations = []
        
        # 1. Calculate Occupant Load
        total_area = sum(s.area_sqm for s in spaces if s.function != "CORRIDOR")
        
        # Density factors (sqm per person) based on NBC
        density_map = {
            "RESIDENTIAL": 12.5,
            "ASSEMBLY": 0.6,
            "OFFICE": 10.0,
            "COMMERCIAL": 3.0
        }
        factor = density_map.get(occupancy_type, 10.0)
        occupant_load = int(total_area / factor) if factor > 0 else 0
        
        # 2. Calculate Exit Capacity (Symbolic)
        # Exit capacity factor: 10mm per person for doors
        required_width_mm = occupant_load * 10
        
        exit_doors = [d for d in doors if d.classification.sub_category == "EMERGENCY_EXIT" or d.is_emergency_exit]
        actual_width_mm = len(exit_doors) * 1000 # Assume 1000mm per exit door for symbolic layer
        
        if actual_width_mm < required_width_mm:
            violations.append(BIMRuleViolation(
                violation_id="OCC_CAPACITY_FAIL",
                element_id="BUILDING_EXITS",
                semantic_type="CIRCULATION",
                rule_id="NBC_EXIT_CAPACITY",
                severity="CRITICAL",
                message=f"Exit capacity {actual_width_mm}mm is insufficient for load of {occupant_load} persons.",
                reasoning_trace=[f"Load: {occupant_load}", f"Required: {required_width_mm}mm", f"Actual: {actual_width_mm}mm"],
                fix_recommendation="Add more emergency exits or increase width of existing exits."
            ))

        return BIMOccupancyResult(
            status="PASS" if not violations else "FAIL",
            occupant_load=occupant_load,
            exit_capacity_required=float(required_width_mm),
            exit_capacity_actual=float(actual_width_mm),
            violations=violations
        )
