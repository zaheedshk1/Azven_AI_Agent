from typing import List, Dict, Any, Tuple
from src.planning.models.room_model import Room

class AdjacencyEngine:
    """
    Evaluates room relationships and detects adjacency violations.
    """
    
    def __init__(self):
        # Default preference matrix: (Type A, Type B) -> score (1 to 10)
        # KEYS MUST BE ALPHABETICALLY SORTED TUPLES
        self.preferences = {
            ("DINING", "KITCHEN"): 10,
            ("DINING", "LIVING"): 8,
            ("BATHROOM", "BEDROOM"): 9,
            ("BEDROOM", "KITCHEN"): 2,
            ("BEDROOM", "LIVING"): 5,
            ("EMERGENCY", "ICU"): 10,
            ("ICU", "WAITING"): 2
        }

    def evaluate_adjacencies(self, rooms: List[Room]) -> List[Dict[str, Any]]:
        """
        Detects conflicts in current room adjacencies.
        """
        violations = []
        room_map = {r.room_id: r for r in rooms}
        
        for room in rooms:
            for adj_id in room.adjacencies:
                if adj_id not in room_map:
                    continue
                
                adj_room = room_map[adj_id]
                pair = tuple(sorted([room.room_type.upper(), adj_room.room_type.upper()]))
                
                score = self.preferences.get(pair, 5) # Default neutral
                
                if score <= 3:
                    violations.append({
                        "type": "ADJACENCY_CONFLICT",
                        "severity": "MEDIUM",
                        "rooms": [room.room_id, adj_id],
                        "reason": f"Undesirable adjacency between {room.room_type} and {adj_room.room_type}."
                    })
                    
        return violations

    def get_recommendations(self, rooms: List[Room]) -> List[str]:
        """
        Suggests missing highly desirable adjacencies.
        """
        recommendations = []
        room_map = {r.room_id: r for r in rooms}
        
        for room in rooms:
            for (type_a, type_b), score in self.preferences.items():
                if score >= 9:
                    target_type = None
                    if room.room_type.upper() == type_a:
                        target_type = type_b
                    elif room.room_type.upper() == type_b:
                        target_type = type_a
                        
                    if target_type:
                        # Check if any room of target_type is adjacent
                        has_adj = any(room_map[aid].room_type.upper() == target_type for aid in room.adjacencies if aid in room_map)
                        if not has_adj:
                            recommendations.append(f"Connect {room.name} ({room.room_type}) to a {target_type} for better functional flow.")
                            
        return list(set(recommendations))
