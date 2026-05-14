from typing import List, Dict, Any
from ..models.validation_models import BIMRuleViolation
from src.bim.semantic.models.semantic_models import SemanticWall, SemanticSpace

class BIMDimensionEngine:
    """
    Validates physical dimensions (widths, areas) from BIM semantic models.
    """
    def validate_dimensions(self, spaces: List[SemanticSpace], elements: List[Dict[str, Any]]) -> List[BIMRuleViolation]:
        violations = []
        for s in spaces:
            # 1. Corridor Width Validation
            if s.function == "CORRIDOR":
                # In a real system, we'd extract width from BIM geometry/properties
                # Using dummy property for symbolic validation
                width = s.metadata.get("width_mm", 1200)
                if width < 1000:
                    violations.append(BIMRuleViolation(
                        violation_id=f"DIM_CORR_{s.global_id}",
                        element_id=s.global_id,
                        semantic_type="CIRCULATION",
                        rule_id="NBC_CORRIDOR_MIN_WIDTH",
                        severity="HIGH",
                        message=f"Corridor width {width}mm is below the 1000mm minimum requirement.",
                        reasoning_trace=["Function: CORRIDOR", f"Actual: {width}mm", "Required: 1000mm"],
                        fix_recommendation="Increase corridor width to at least 1000mm."
                    ))
            
            # 2. Minimum Room Area Validation
            if s.function == "BEDROOM":
                min_area = 9.5 # NBC requirement for habitable room
                if s.area_sqm < min_area:
                    violations.append(BIMRuleViolation(
                        violation_id=f"DIM_AREA_{s.global_id}",
                        element_id=s.global_id,
                        semantic_type="SPATIAL_ZONE",
                        rule_id="NBC_MIN_HABITABLE_AREA",
                        severity="MEDIUM",
                        message=f"Bedroom area {s.area_sqm}sqm is below the {min_area}sqm minimum.",
                        reasoning_trace=["Function: BEDROOM", f"Actual: {s.area_sqm}sqm", f"Required: {min_area}sqm"],
                        fix_recommendation=f"Increase room size to at least {min_area}sqm."
                    ))
                    
        return violations
