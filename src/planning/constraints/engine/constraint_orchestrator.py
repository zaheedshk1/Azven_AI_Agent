from datetime import datetime
from typing import List, Dict, Any
from src.planning.constraints.models.compliance_result_model import ComplianceResult
from src.planning.constraints.engine.dimensional_engine import DimensionalEngine
from src.planning.constraints.engine.occupancy_engine import OccupancyEngine
from src.planning.constraints.engine.accessibility_engine import AccessibilityEngine
from src.planning.constraints.engine.egress_engine import EgressEngine

class ConstraintOrchestrator:
    """
    Coordinates all constraint engines to provide a comprehensive compliance report.
    """
    
    def __init__(self):
        self.dim_engine = DimensionalEngine()
        self.occ_engine = OccupancyEngine()
        self.acc_engine = AccessibilityEngine()
        self.egress_engine = EgressEngine()

    def evaluate_compliance(self, project_id: str, data: Dict[str, Any]) -> ComplianceResult:
        """
        Runs all constraint checks and calculates an overall score.
        """
        # 1. Dimensional Check
        dim_violations = self.dim_engine.validate_dimensions(data.get("dimensions", {}))
        dim_score = 1.0 - (len(dim_violations) * 0.1)
        
        # 2. Occupancy Check
        occ_res = self.occ_engine.evaluate_occupancy(data.get("rooms", []))
        occ_score = 1.0 - (len(occ_res.violations) * 0.1)
        
        # 3. Accessibility Check
        acc_res = self.acc_engine.validate_accessibility(data.get("accessibility", {}))
        acc_score = acc_res.score
        
        # 4. Egress Check
        egress_res = self.egress_engine.analyze_egress(data.get("egress", {}))
        egress_score = egress_res.compliance_score
        
        # Calculate Overall Score
        overall_score = (dim_score + occ_score + acc_score + egress_score) / 4.0
        
        # All violations for the result
        all_violations = dim_violations
        # Map strings to ConstraintViolation model for other engines if needed
        # For now, we'll keep them as lists in the result model if we want, 
        # but the model expects ConstraintViolation objects.
        
        return ComplianceResult(
            project_id=project_id,
            overall_score=round(max(0.0, overall_score), 2),
            dimensional_score=round(max(0.0, dim_score), 2),
            occupancy_score=round(max(0.0, occ_score), 2),
            accessibility_score=round(max(0.0, acc_score), 2),
            egress_score=round(max(0.0, egress_score), 2),
            violations=all_violations,
            timestamp=datetime.now().isoformat()
        )
