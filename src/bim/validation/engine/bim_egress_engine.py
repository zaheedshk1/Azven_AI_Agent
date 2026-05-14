from typing import List, Dict, Any
from ..models.validation_models import BIMRuleViolation, BIMEgressResult
from src.bim.semantic.models.semantic_models import SemanticDoor, SemanticCirculation

class BIMEgressEngine:
    """
    Validates evacuation routes, exit counts, and continuity in BIM.
    """
    def validate_egress(self, 
                        doors: List[SemanticDoor],
                        circulation: List[SemanticCirculation]) -> BIMEgressResult:
        violations = []
        score = 100.0
        
        # 1. Minimum Exit Count
        exit_doors = [d for d in doors if d.classification.sub_category == "EMERGENCY_EXIT" or d.is_emergency_exit]
        if len(exit_doors) < 2:
            violations.append(BIMRuleViolation(
                violation_id="EGRESS_COUNT_FAIL",
                element_id="EXITS",
                semantic_type="CIRCULATION",
                rule_id="NBC_MIN_EXITS",
                severity="CRITICAL",
                message=f"Only {len(exit_doors)} exits found. Minimum 2 required for safety.",
                reasoning_trace=[f"Exits: {len(exit_doors)}", "Required: 2"],
                fix_recommendation="Provide at least two independent exit points."
            ))
            score -= 40.0
            
        # 2. Egress Continuity (Symbolic)
        for path in circulation:
            if path.type == "EMERGENCY" and not path.is_continuous:
                violations.append(BIMRuleViolation(
                    violation_id=f"EGRESS_BREAK_{path.path_id}",
                    element_id=path.path_id,
                    semantic_type="CIRCULATION",
                    rule_id="EGRESS_CONTINUITY",
                    severity="CRITICAL",
                    message="Evacuation path discontinuity detected.",
                    reasoning_trace=["Path: " + path.path_id, "IsContinuous: False"],
                    fix_recommendation="Ensure the evacuation path is unobstructed and continuous to an exit."
                ))
                score -= 30.0

        return BIMEgressResult(
            status="PASS" if score > 50 else "FAIL",
            score=max(0.0, score),
            violations=violations
        )
