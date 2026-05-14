from typing import Dict, Any, List
from .occupancy_simulator import OccupancySimulator
from .evacuation_simulator import EvacuationSimulator
from .circulation_simulator import CirculationSimulator
from .zoning_simulator import ZoningSimulator
from .accessibility_simulator import AccessibilitySimulator
from .risk_engine import RiskEngine
from .comparison_engine import ComparisonEngine
from ..models.scenario_model import SimulationScoreModel

class SimulationOrchestrator:
    """
    Orchestrates all planning simulations.
    """
    def __init__(self):
        self.occupancy = OccupancySimulator()
        self.evacuation = EvacuationSimulator()
        self.circulation = CirculationSimulator()
        self.zoning = ZoningSimulator()
        self.accessibility = AccessibilitySimulator()
        self.risk = RiskEngine()
        self.comparison = ComparisonEngine()

    def run_full_simulation(self, data: Dict[str, Any]) -> Dict[str, Any]:
        results = {
            "occupancy": self.occupancy.simulate(data.get("occupancy", {})),
            "evacuation": self.evacuation.simulate(data.get("evacuation", {})),
            "circulation": self.circulation.simulate(data.get("circulation", {})),
            "zoning": self.zoning.simulate(data.get("zoning", {})),
            "accessibility": self.accessibility.simulate(data.get("accessibility", {}))
        }
        
        risks = self.risk.calculate_risk(results)
        
        # Calculate overall score
        safety_score = 1.0 - ((risks.safety_risk + risks.evacuation_risk) / 2.0)
        efficiency_score = 1.0 - risks.circulation_instability
        accessibility_score = 1.0 - risks.accessibility_risk
        
        overall_score = (safety_score * 0.5) + (efficiency_score * 0.3) + (accessibility_score * 0.2)
        
        risk_level = "LOW"
        if any(r >= 0.7 for r in [risks.safety_risk, risks.evacuation_risk, risks.accessibility_risk]):
            risk_level = "HIGH"
        if any(r == 1.0 for r in [risks.safety_risk, risks.evacuation_risk]):
            risk_level = "CRITICAL"

        results["summary"] = SimulationScoreModel(
            overall_score=overall_score,
            safety_score=safety_score,
            efficiency_score=efficiency_score,
            accessibility_score=accessibility_score,
            risk_level=risk_level
        ).dict()
        
        results["risks"] = risks.dict()
        
        return results
