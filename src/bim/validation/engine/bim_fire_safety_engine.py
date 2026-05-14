from typing import List, Dict, Any
from ..models.validation_models import BIMRuleViolation, BIMFireSafetyResult
from src.bim.semantic.models.semantic_models import SemanticSpace, SemanticDoor, SemanticCirculation

class BIMFireSafetyEngine:
    """
    Validates fire safety logic, travel distances, and dead-ends in BIM.
    """
    def validate_fire_safety(self, 
                             spaces: List[SemanticSpace], 
                             doors: List[SemanticDoor],
                             circulation: List[SemanticCirculation]) -> BIMFireSafetyResult:
        violations = []
        score = 100.0
        
        # 1. Travel Distance Check (Symbolic)
        for path in circulation:
            # In a real system, we'd calculate actual path length from BIM geometry
            # Using dummy metadata for symbolic validation
            length = path.metadata.get("length_m", 20.0)
            max_allowed = 30.0 # Standard NBC for most occupancies
            
            if length > max_allowed:
                violations.append(BIMRuleViolation(
                    violation_id=f"FIRE_DIST_{path.path_id}",
                    element_id=path.path_id,
                    semantic_type="CIRCULATION",
                    rule_id="NBC_MAX_TRAVEL_DISTANCE",
                    severity="CRITICAL",
                    message=f"Travel distance {length}m exceeds the {max_allowed}m limit.",
                    reasoning_trace=[f"Type: {path.type}", f"Actual: {length}m", f"Limit: {max_allowed}m"],
                    fix_recommendation="Add an additional fire exit to reduce travel distance."
                ))
                score -= 30.0
                
        # 2. Dead-End Corridor Check
        for path in circulation:
            if path.type == "HORIZONTAL" and path.metadata.get("is_dead_end", False):
                length = path.metadata.get("length_m", 5.0)
                if length > 6.0: # NBC limit for dead-ends
                    violations.append(BIMRuleViolation(
                        violation_id=f"FIRE_DEAD_{path.path_id}",
                        element_id=path.path_id,
                        semantic_type="CIRCULATION",
                        rule_id="NBC_MAX_DEAD_END",
                        severity="HIGH",
                        message=f"Dead-end corridor length {length}m exceeds 6m limit.",
                        reasoning_trace=["Type: DEAD_END", f"Actual: {length}m", "Limit: 6m"],
                        fix_recommendation="Add a secondary exit path from the dead-end zone."
                    ))
                    score -= 20.0

        return BIMFireSafetyResult(
            status="PASS" if score > 60 else "FAIL",
            score=max(0.0, score),
            violations=violations
        )
