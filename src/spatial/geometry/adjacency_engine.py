from typing import List, Dict, Any
from ..models.spatial_models import AdjacencyResult

class AdjacencyEngine:
    """
    Analyzes room connectivity, shared boundaries, and connection types.
    """
    def analyze_adjacency(self, room_id: str, rooms: List[Dict[str, Any]]) -> AdjacencyResult:
        # Symbolic check for adjacent rooms
        this_room = next((r for r in rooms if r["id"] == room_id), None)
        if not this_room:
            return AdjacencyResult(room_id=room_id, adjacent_rooms=[], connection_type="NONE")
            
        adjacents = []
        for r in rooms:
            if r["id"] == room_id: continue
            shared = set(this_room.get("boundaries", [])) & set(r.get("boundaries", []))
            if shared:
                adjacents.append(r["id"])
                
        return AdjacencyResult(
            room_id=room_id,
            adjacent_rooms=adjacents,
            connection_type="SHARED_WALL" if adjacents else "NONE"
        )
