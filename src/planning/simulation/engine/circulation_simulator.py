from typing import Dict, Any

class CirculationSimulator:
    """
    Analyzes peak movement loads, visitor traffic, and vertical circulation.
    """
    def simulate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        visitor_load = data.get("visitor_load", 100)
        corridor_width = data.get("corridor_width_mm", 1200)
        lift_capacity = data.get("lift_capacity_persons", 10)
        
        # Heuristic: 1.0m width per 100 visitors (simplified)
        corridor_stress = (visitor_load / 100) / (corridor_width / 1000)
        
        # Lift demand
        lift_stress = visitor_load / max(1, lift_capacity * 5) # Assuming 5 cycles/hour
        
        risk = "LOW"
        if corridor_stress > 1.5 or lift_stress > 2.0:
            risk = "HIGH"
        elif corridor_stress > 1.0 or lift_stress > 1.2:
            risk = "MEDIUM"
            
        return {
            "corridor_stress_index": corridor_stress,
            "lift_stress_index": lift_stress,
            "risk_level": risk,
            "bottlenecks": ["LIFTS"] if lift_stress > 1.2 else []
        }
