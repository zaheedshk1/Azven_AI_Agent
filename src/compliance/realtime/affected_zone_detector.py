from typing import List, Dict, Any, Set
from src.design_studio_ai.sync.sync_models import SyncUpdate, GeometryDelta

class AffectedZoneDetector:
    """
    Identifies which rooms or zones are impacted by a geometry update.
    Ensures that only relevant parts of the project are re-validated.
    """
    def __init__(self):
        pass

    def detect_affected_zones(self, update: SyncUpdate, topology: List[Dict[str, Any]]) -> Set[str]:
        """
        Determines affected room IDs based on geometric deltas and topological adjacencies.
        """
        affected_rooms: Set[str] = set()
        
        for delta in update.deltas:
            # 1. Direct room impact
            if delta.element_type == "ROOM":
                affected_rooms.add(delta.element_id)
            
            # 2. Indirect impact via wall/opening changes
            # If a wall changes, find rooms associated with that wall in topology
            element_id = delta.element_id
            for rel in topology:
                # Assuming topology relations mention element_ids of walls or rooms
                if element_id in rel.get("elements", []):
                    if rel.get("type") == "ROOM":
                        affected_rooms.add(rel.get("id"))
                    elif "room_id" in rel:
                        affected_rooms.add(rel["room_id"])
                
                # Also check adjacent rooms if a shared boundary changes
                if rel.get("relationship") == "ADJACENT":
                    rooms = rel.get("rooms", [])
                    # If any element in delta is part of this adjacency, both rooms are affected
                    if element_id in rel.get("shared_elements", []):
                        affected_rooms.update(rooms)

        # If it's a FULL update, we might consider everything affected or use a heuristic
        if not update.deltas and update.full_geometry:
            # In Phase 23.3 we might just re-validate everything for full sync
            pass

        return affected_rooms
