from typing import List, Dict, Any
from ..models.validation_models import BIMRuleViolation, BIMAccessibilityResult
from src.bim.semantic.models.semantic_models import SemanticSpace, SemanticDoor, SemanticRelationship

class BIMAccessibilityEngine:
    """
    Validates barrier-free compliance and accessibility routes in BIM.
    """
    def validate_accessibility(self, 
                               spaces: List[SemanticSpace], 
                               doors: List[SemanticDoor],
                               relationships: List[SemanticRelationship]) -> BIMAccessibilityResult:
        violations = []
        score = 100.0
        
        # 1. Inaccessible Room Check
        for s in spaces:
            if s.function in ["TOILET", "BEDROOM"] and not s.is_accessible:
                violations.append(BIMRuleViolation(
                    violation_id=f"ACC_ISOLATED_{s.global_id}",
                    element_id=s.global_id,
                    semantic_type="SPATIAL_ZONE",
                    rule_id="BARRIER_FREE_ACCESS",
                    severity="CRITICAL",
                    message=f"Room {s.global_id} ({s.function}) is marked as inaccessible.",
                    reasoning_trace=["Function: " + s.function, "IsAccessible: False"],
                    fix_recommendation="Ensure the room meets barrier-free design standards."
                ))
                score -= 20.0
        
        # 2. Door Width for Wheelchair Access
        for d in doors:
            if not d.is_accessible:
                violations.append(BIMRuleViolation(
                    violation_id=f"ACC_DOOR_{d.global_id}",
                    element_id=d.global_id,
                    semantic_type="ACCESS_POINT",
                    rule_id="ADA_MIN_DOOR_WIDTH",
                    severity="HIGH",
                    message=f"Door {d.global_id} does not meet accessibility width requirements.",
                    reasoning_trace=["Type: DOOR", "IsAccessible: False"],
                    fix_recommendation="Increase door clear opening to at least 900mm."
                ))
                score -= 15.0

        return BIMAccessibilityResult(
            status="PASS" if score > 70 else "FAIL",
            score=max(0.0, score),
            violations=violations
        )
