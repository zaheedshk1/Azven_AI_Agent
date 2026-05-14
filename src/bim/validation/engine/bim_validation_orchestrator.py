from typing import List, Dict, Any
from .bim_dimension_engine import BIMDimensionEngine
from .bim_accessibility_engine import BIMAccessibilityEngine
from .bim_fire_safety_engine import BIMFireSafetyEngine
from .bim_occupancy_engine import BIMOccupancyEngine
from .bim_egress_engine import BIMEgressEngine
from ..models.validation_models import (
    BIMValidationResult, BIMRuleViolation, BIMRecommendation, 
    BIMComplianceScore, BIMValidationTrace
)
from src.bim.semantic.engine.bim_semantic_orchestrator import BIMSemanticOrchestrator

class BIMValidationOrchestrator:
    """
    Orchestrates full BIM compliance validation across multiple architectural domains.
    """
    def __init__(self):
        self.semantic_orchestrator = BIMSemanticOrchestrator()
        self.dimensions = BIMDimensionEngine()
        self.accessibility = BIMAccessibilityEngine()
        self.fire_safety = BIMFireSafetyEngine()
        self.occupancy = BIMOccupancyEngine()
        self.egress = BIMEgressEngine()

    def validate_bim(self, ifc_data: Dict[str, Any], jurisdiction: str = "GLOBAL", occupancy_type: str = "RESIDENTIAL") -> BIMValidationResult:
        traces = []
        # 1. Get Semantic Intelligence
        semantic_result = self.semantic_orchestrator.analyze_semantics(ifc_data)
        traces.append(BIMValidationTrace(
            step="SEMANTIC_INTERPRETATION",
            input="Raw IFC Data",
            logic="IFC Parser + Semantic Classifier",
            result=f"Extracted {len(semantic_result.spaces)} spaces and {len(semantic_result.walls)} walls."
        ))

        # 2. Run Validation Domains
        violations = []
        
        # Dimension Checks
        dim_violations = self.dimensions.validate_dimensions(semantic_result.spaces, ifc_data.get("entities", []))
        violations.extend(dim_violations)
        
        # Accessibility Checks
        acc_result = self.accessibility.validate_accessibility(
            semantic_result.spaces, semantic_result.doors, semantic_result.relationships
        )
        violations.extend(acc_result.violations)
        
        # Fire Safety Checks
        fire_result = self.fire_safety.validate_fire_safety(
            semantic_result.spaces, semantic_result.doors, semantic_result.circulation_paths
        )
        violations.extend(fire_result.violations)
        
        # Occupancy Checks
        occ_result = self.occupancy.validate_occupancy(
            semantic_result.spaces, semantic_result.doors, occupancy_type
        )
        violations.extend(occ_result.violations)
        
        # Egress Checks
        egress_result = self.egress.validate_egress(semantic_result.doors, semantic_result.circulation_paths)
        violations.extend(egress_result.violations)

        # 3. Generate Recommendations
        recommendations = []
        for v in violations:
            if v.fix_recommendation:
                recommendations.append(BIMRecommendation(
                    element_id=v.element_id,
                    type="FIX",
                    description=v.fix_recommendation,
                    impact=f"Resolves {v.rule_id}",
                    priority=v.severity
                ))

        # 4. Calculate Scores
        overall_score = (acc_result.score + fire_result.score + egress_result.score) / 3
        has_critical = any(v.severity == "CRITICAL" for v in violations)

        compliance_score = BIMComplianceScore(
            overall_score=overall_score,
            accessibility_index=acc_result.score,
            fire_safety_index=fire_result.score,
            spatial_efficiency_index=85.0 # Dummy score for efficiency
        )

        return BIMValidationResult(
            status="FAIL" if has_critical or overall_score < 70 else "PASS",
            compliance_score=compliance_score,
            violations=violations,
            recommendations=recommendations,
            traces=traces,
            metadata={"jurisdiction": jurisdiction, "occupancy_type": occupancy_type}
        )
