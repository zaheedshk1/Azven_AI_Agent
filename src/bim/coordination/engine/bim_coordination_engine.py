from typing import List, Dict, Any
from .bim_clash_engine import BIMClashEngine
from .bim_mep_coordination_engine import BIMMEPCoordinationEngine
from .bim_structural_coordination_engine import BIMStructuralCoordinationEngine
from .bim_vertical_routing_engine import BIMVerticalRoutingEngine
from .bim_accessibility_coordination_engine import BIMAccessibilityCoordinationEngine
from .bim_fire_coordination_engine import BIMFireCoordinationEngine
from .bim_clearance_engine import BIMClearanceEngine
from .bim_system_conflict_engine import BIMSystemConflictEngine
from ..models.coordination_models import BIMCoordinationResult, BIMCoordinationRecommendation, BIMCoordinationTrace
from src.bim.ifc.engine.ifc_parser import IFCParser

class BIMCoordinationEngine:
    """
    Coordinates building systems and detects cross-domain conflicts.
    """
    def __init__(self):
        self.clash = BIMClashEngine()
        self.mep = BIMMEPCoordinationEngine()
        self.structural = BIMStructuralCoordinationEngine()
        self.vertical = BIMVerticalRoutingEngine()
        self.accessibility = BIMAccessibilityCoordinationEngine()
        self.fire = BIMFireCoordinationEngine()
        self.clearance = BIMClearanceEngine()
        self.system_conflict = BIMSystemConflictEngine()
        self.parser = IFCParser()

    def run_coordination(self, ifc_data: Dict[str, Any]) -> BIMCoordinationResult:
        traces = []
        
        # 1. Parse Data
        project = self.parser.parse_raw(ifc_data)
        entities = project.entities
        relationships = project.relationships
        
        # 2. Run Engines
        clashes = self.clash.detect_clashes(entities, relationships)
        mep_conflicts = self.mep.coordinate_mep(entities)
        struct_clashes = self.structural.coordinate_structural(entities)
        vert_results = self.vertical.analyze_vertical_routing(entities)
        acc_conflicts = self.accessibility.coordinate_accessibility(entities)
        fire_conflicts = self.fire.coordinate_fire_safety(entities)
        clearance_violations = self.clearance.check_clearances(entities)
        sys_conflicts = self.system_conflict.analyze_system_conflicts(entities)
        
        # 3. Combine results
        all_clashes = clashes + struct_clashes
        all_sys_conflicts = mep_conflicts + acc_conflicts + fire_conflicts + sys_conflicts
        
        # 4. Generate Recommendations
        recommendations = []
        for c in all_clashes:
            recommendations.append(BIMCoordinationRecommendation(
                recommendation_id=f"REC_{c.clash_id}",
                type="RELOCATE",
                description=c.recommendation,
                impact_on_other_systems="Minimal structural impact.",
                priority=c.severity
            ))
            
        for sc in all_sys_conflicts:
             recommendations.append(BIMCoordinationRecommendation(
                recommendation_id=f"REC_{sc.conflict_id}",
                type="REROUTE",
                description=sc.impact,
                impact_on_other_systems="Requires multi-system alignment.",
                priority=sc.priority
            ))

        status = "SUCCESS" if not any(c.severity == "CRITICAL" for c in all_clashes) else "FAIL"

        return BIMCoordinationResult(
            status=status,
            clashes=all_clashes,
            system_conflicts=all_sys_conflicts,
            vertical_routing=vert_results,
            recommendations=recommendations,
            metadata={"total_entities": len(entities)}
        )
