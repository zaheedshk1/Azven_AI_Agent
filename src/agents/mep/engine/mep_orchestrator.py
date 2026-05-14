from typing import List, Dict, Any
from .hvac_engine import HVACEngine
from .plumbing_engine import PlumbingEngine
from .electrical_engine import ElectricalEngine
from .shaft_coordination_engine import ShaftCoordinationEngine
from .clash_detection_engine import ClashDetectionEngine
from ..models.mep_models import MEPResult

class MEPOrchestrator:
    """
    Synthesizes MEP intelligence from specialized engines.
    """
    def __init__(self):
        self.hvac = HVACEngine()
        self.plumbing = PlumbingEngine()
        self.electrical = ElectricalEngine()
        self.shaft = ShaftCoordinationEngine()
        self.clash = ClashDetectionEngine()

    def analyze_coordination(self, data: Dict[str, Any]) -> MEPResult:
        hvac_res = self.hvac.analyze(data.get("hvac", {}))
        plumbing_res = self.plumbing.analyze(data.get("plumbing", {}))
        elec_res = self.electrical.analyze(data.get("electrical", {}))
        shaft_conflicts = self.shaft.analyze(data.get("shafts", {}))
        clashes = self.clash.analyze(data.get("clashes", {}))
        
        reasoning = []
        recommendations = []
        
        # HVAC reasoning
        if not hvac_res.continuity:
            reasoning.append("HVAC system lacks continuity across defined zones.")
            recommendations.append("Connect dead zones to the primary ventilation loop.")
            
        # Plumbing reasoning
        if not plumbing_res.stack_integrity or plumbing_res.wet_area_conflicts:
            reasoning.append("Plumbing stack violations or misalignments detected.")
            for c in plumbing_res.wet_area_conflicts:
                reasoning.append(f"Plumbing conflict: {c}")
            recommendations.append("Align wet areas vertically with dedicated plumbing shafts.")

        # Electrical reasoning
        if not elec_res.emergency_routing:
            reasoning.append("Critical emergency power routing is incomplete.")
            recommendations.append("Verify backup power connectivity for all emergency circuits.")

        # Shaft/Clash reasoning
        if shaft_conflicts:
            reasoning.append(f"Detected {len(shaft_conflicts)} vertical shaft coordination issues.")
            recommendations.append("Review shaft service compatibility (e.g., Electrical vs Plumbing).")
            
        if clashes:
            reasoning.append(f"Detected {len(clashes)} symbolic MEP service clashes.")
            recommendations.append("Adjust service routing to avoid hard clashes with structural elements.")

        # Calculate Score
        base_score = 100
        penalties = (
            (len(hvac_res.dead_zones) * 10) +
            (len(plumbing_res.wet_area_conflicts) * 15) +
            (len(shaft_conflicts) * 20) +
            (len(clashes) * 10)
        )
        score = max(0, base_score - penalties)
        
        status = "PASS" if score > 70 else "FAIL"
        if not hvac_res.continuity or not elec_res.emergency_routing:
            status = "CRITICAL" # Safety/Functionality failure

        return MEPResult(
            status=status,
            score=score / 100.0,
            reasoning=reasoning if reasoning else ["MEP coordination is symbolically compliant."],
            recommendations=recommendations,
            metadata={
                "hvac": hvac_res.dict(),
                "plumbing": plumbing_res.dict(),
                "electrical": elec_res.dict(),
                "shaft_conflicts": [c.dict() for c in shaft_conflicts],
                "clashes": [c.dict() for c in clashes]
            }
        )
