import math
from typing import List, Dict, Any
from src.planning.constraints.models.occupancy_model import OccupancyData, OccupancyResult

class OccupancyEngine:
    """
    Calculates occupant load and exit capacity requirements.
    """
    
    def __init__(self):
        # Occupant Load Factors (sqm per person)
        self.load_factors = {
            "RESIDENTIAL": 12.5,
            "OFFICE": 10.0,
            "ASSEMBLY": 0.6,
            "EDUCATIONAL": 4.0,
            "MERCANTILE": 3.0
        }

    def evaluate_occupancy(self, rooms: List[Dict[str, Any]]) -> OccupancyResult:
        """
        Calculates total load and flags overcrowding.
        """
        room_details = []
        total_load = 0
        violations = []
        
        for r in rooms:
            room_type = r.get("building_type", "RESIDENTIAL").upper()
            factor = self.load_factors.get(room_type, 12.5)
            area = r.get("area", 0)
            
            calc_load = math.ceil(area / factor)
            total_load += calc_load
            
            # Simplified exit capacity: 1 exit per 50 people or based on width
            # Assume each room has a door width provided
            door_width = r.get("door_width", 900)
            # 50 people per 500mm of exit width
            exit_cap = (door_width / 500) * 50
            
            is_safe = exit_cap >= calc_load
            if not is_safe:
                violations.append(f"Room {r.get('name')} (Load: {calc_load}) exceeds exit capacity ({int(exit_cap)}).")
                
            room_details.append(OccupancyData(
                room_id=r.get("room_id", "Unknown"),
                room_type=room_type,
                area=area,
                occupant_load_factor=factor,
                calculated_load=calc_load,
                exit_capacity=int(exit_cap),
                is_safe=is_safe
            ))
            
        return OccupancyResult(
            total_load=total_load,
            total_exit_capacity=sum(d.exit_capacity for d in room_details),
            room_details=room_details,
            violations=violations
        )
