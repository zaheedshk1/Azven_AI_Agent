from typing import List, Dict, Any
from src.planning.multifloor.models.elevator_model import ElevatorModel, Elevator

class ElevatorEngine:
    """
    Evaluates vertical transport capacity and adequacy.
    """
    
    def analyze_elevators(self, elevators: List[Dict[str, Any]], total_occupancy: int) -> ElevatorModel:
        elevs = [Elevator(**e) for e in elevators]
        total_cap = sum(e.capacity_persons for e in elevs)
        
        # Requirement: 1 person capacity per 100 occupants (simplified)
        req_cap = max(1, total_occupancy // 100)
        ratio = total_cap / req_cap if req_cap > 0 else 1.0
        
        violations = []
        if ratio < 0.8:
            violations.append(f"Insufficient elevator capacity. Required: {req_cap}, Actual: {total_cap}")
        
        # Check if all floors are served
        # Assume floors are 0 to N
        all_floors_served = True # Simplified
        
        return ElevatorModel(
            elevators=elevs,
            total_capacity=total_cap,
            adequacy_ratio=round(ratio, 2),
            is_adequate=ratio >= 0.8,
            violations=violations
        )
