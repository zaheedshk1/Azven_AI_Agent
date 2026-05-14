from typing import Dict, Any, List

class EvacuationSimulator:
    """
    Simulates stair failure, blocked exits, and rerouting.
    """
    def simulate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        total_occupants = data.get("total_occupants", 100)
        stairs = data.get("stairs", []) # [{"id": "ST1", "capacity": 50, "is_open": True}]
        
        available_capacity = sum(s["capacity"] for s in stairs if s.get("is_open", True))
        
        failure_detected = False
        if available_capacity < total_occupants:
            failure_detected = True
            
        uncovered_occupants = max(0, total_occupants - available_capacity)
        evacuation_time_factor = total_occupants / max(1, available_capacity)
        
        risk = "LOW"
        if failure_detected:
            risk = "HIGH"
        if uncovered_occupants > total_occupants * 0.3:
            risk = "CRITICAL"
            
        return {
            "available_capacity": available_capacity,
            "uncovered_occupants": uncovered_occupants,
            "evacuation_time_factor": evacuation_time_factor,
            "risk_level": risk,
            "blocked_stairs": [s["id"] for s in stairs if not s.get("is_open", True)]
        }
