from typing import Dict, Any
from ..models.scenario_model import RiskModel

class RiskEngine:
    """
    Generates deterministic planning risk scores.
    """
    def calculate_risk(self, sim_results: Dict[str, Any]) -> RiskModel:
        occ = sim_results.get("occupancy", {})
        evac = sim_results.get("evacuation", {})
        circ = sim_results.get("circulation", {})
        zoning = sim_results.get("zoning", {})
        acc = sim_results.get("accessibility", {})
        
        # Maps risk levels to scores
        risk_map = {"LOW": 0.1, "MEDIUM": 0.4, "HIGH": 0.7, "CRITICAL": 1.0}
        
        return RiskModel(
            safety_risk=risk_map.get(occ.get("risk_level", "LOW"), 0.1),
            evacuation_risk=risk_map.get(evac.get("risk_level", "LOW"), 0.1),
            circulation_instability=risk_map.get(circ.get("risk_level", "LOW"), 0.1),
            zoning_conflict_score=risk_map.get(zoning.get("conflict_level", "LOW"), 0.1),
            accessibility_risk=risk_map.get(acc.get("risk_level", "LOW"), 0.1)
        )
