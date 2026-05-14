from typing import List, Dict, Any
from .overlap_engine import OverlapEngine
from .clearance_engine import ClearanceEngine
from .zoning_constraint_engine import ZoningConstraintEngine
from .accessibility_constraint_engine import AccessibilityConstraintEngine
from .constraint_resolver import ConstraintResolver
from ..models.constraint_models import ConstraintResult

class ConstraintOrchestrator:
    """
    Orchestrates spatial constraint analysis and resolution.
    """
    def __init__(self):
        self.overlap = OverlapEngine()
        self.clearance = ClearanceEngine()
        self.zoning = ZoningConstraintEngine()
        self.accessibility = AccessibilityConstraintEngine()
        self.resolver = ConstraintResolver()

    def analyze_constraints(self, data: Dict[str, Any]) -> ConstraintResult:
        elements = data.get("elements", [])
        relationships = data.get("relationships", [])
        
        conflicts = self.overlap.check_overlaps(elements)
        clearances = self.clearance.check_clearances(elements)
        zoning = self.zoning.check_zoning(relationships)
        accessibility = self.accessibility.check_accessibility(elements)
        
        resolutions = self.resolver.resolve(conflicts, clearances)
        
        status = "PASS" if not (conflicts or clearances or accessibility) else "FAIL"
        
        return ConstraintResult(
            status=status,
            conflicts=conflicts,
            clearance_violations=clearances,
            zoning_conflicts=zoning,
            accessibility_conflicts=accessibility,
            resolutions=resolutions,
            metadata={"processed_elements": len(elements)}
        )
