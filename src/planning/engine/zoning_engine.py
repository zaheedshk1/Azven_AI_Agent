from typing import List, Dict, Any
from src.planning.models.room_model import Room, ZoneType
from src.planning.models.zone_model import Zone

class ZoningEngine:
    """
    Classifies rooms into functional zones and detects zoning violations.
    """
    
    def __init__(self):
        self.type_to_zone = {
            "LIVING": ZoneType.PUBLIC,
            "FOYER": ZoneType.PUBLIC,
            "WAITING": ZoneType.PUBLIC,
            "DINING": ZoneType.SEMI_PUBLIC,
            "KITCHEN": ZoneType.SERVICE,
            "BEDROOM": ZoneType.PRIVATE,
            "BATHROOM": ZoneType.PRIVATE,
            "ICU": ZoneType.EMERGENCY,
            "STAIRCASE": ZoneType.EMERGENCY,
            "ELECTRICAL": ZoneType.SERVICE
        }

    def classify_rooms(self, rooms: List[Room]) -> List[Zone]:
        """
        Groups rooms into zones based on their type.
        """
        zones_map: Dict[ZoneType, List[str]] = {z: [] for z in ZoneType}
        
        for room in rooms:
            if not room.zone:
                room.zone = self.type_to_zone.get(room.room_type.upper(), ZoneType.PUBLIC)
            zones_map[room.zone].append(room.room_id)
            
        return [
            Zone(zone_id=f"ZONE_{z.value}", type=z, rooms=rids)
            for z, rids in zones_map.items() if rids
        ]

    def evaluate_zoning(self, rooms: List[Room]) -> List[Dict[str, Any]]:
        """
        Detects transitions that violate the privacy hierarchy.
        """
        violations = []
        room_map = {r.room_id: r for r in rooms}
        
        # Privacy Hierarchy: PUBLIC (1) -> SEMI_PUBLIC (2) -> PRIVATE (3)
        # Violations occur when jumping more than 1 level directly
        hierarchy = {
            ZoneType.PUBLIC: 1,
            ZoneType.SEMI_PUBLIC: 2,
            ZoneType.PRIVATE: 3,
            ZoneType.SERVICE: 2,
            ZoneType.EMERGENCY: 1
        }
        
        for room in rooms:
            for adj_id in room.adjacencies:
                if adj_id not in room_map: continue
                adj_room = room_map[adj_id]
                
                level_a = hierarchy.get(room.zone, 1)
                level_b = hierarchy.get(adj_room.zone, 1)
                
                if abs(level_a - level_b) > 1:
                    violations.append({
                        "type": "ZONE_TRANSITION_VIOLATION",
                        "severity": "HIGH",
                        "rooms": [room.room_id, adj_id],
                        "reason": f"Direct transition from {room.zone} to {adj_room.zone} skips privacy hierarchy levels."
                    })
                    
        return violations
