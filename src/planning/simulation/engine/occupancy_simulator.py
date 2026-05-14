from typing import Dict, Any
from ..models.scenario_model import OccupancyScenarioModel

class OccupancySimulator:
    """
    Simulates occupancy growth, crowd density, and exit demand.
    """
    def simulate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        base = data.get("base_occupancy", 100)
        growth = data.get("growth_factor", 0.0)
        exit_width = data.get("total_exit_width_mm", 2000)
        
        projected = int(base * (1 + growth))
        # NBC standard: ~12.5mm per person for stairways (simplified)
        required_width = projected * 12.5
        
        capacity_ratio = exit_width / max(1, required_width)
        
        risk = "LOW"
        if capacity_ratio < 0.6:
            risk = "CRITICAL"
        elif capacity_ratio < 0.8:
            risk = "HIGH"
        elif capacity_ratio < 1.0:
            risk = "MEDIUM"
            
        return {
            "projected_occupancy": projected,
            "required_exit_width": required_width,
            "actual_exit_width": exit_width,
            "capacity_ratio": capacity_ratio,
            "risk_level": risk,
            "bottlenecks": ["EXITS"] if capacity_ratio < 1.0 else []
        }
