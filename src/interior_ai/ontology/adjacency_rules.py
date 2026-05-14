from typing import List, Dict, Any
from .room_types import RoomType

class InteriorAdjacencyRules:
    """
    Semantic adjacency rules for interior spaces.
    """
    
    RECOMMENDED = [
        (RoomType.KITCHEN, RoomType.DINING_ROOM),
        (RoomType.DINING_ROOM, RoomType.LIVING_ROOM),
        (RoomType.BEDROOM, RoomType.TOILET),
        (RoomType.MASTER_BEDROOM, RoomType.TOILET),
        (RoomType.MASTER_BEDROOM, RoomType.WALK_IN_WARDROBE),
        (RoomType.LIVING_ROOM, RoomType.BALCONY),
        (RoomType.KITCHEN, RoomType.UTILITY_AREA),
        (RoomType.FOYER, RoomType.LIVING_ROOM)
    ]
    
    DISCOURAGED = [
        (RoomType.TOILET, RoomType.DINING_ROOM),
        (RoomType.TOILET, RoomType.KITCHEN),
        (RoomType.BEDROOM, RoomType.KITCHEN), # Directly connected
        (RoomType.POWDER_ROOM, RoomType.DINING_ROOM)
    ]
    
    MANDATORY_SEPARATION = [
        # Some jurisdictions or cultural norms might require this
    ]

    @classmethod
    def get_status(cls, room_a: RoomType, room_b: RoomType) -> str:
        pair = tuple(sorted([room_a, room_b]))
        
        for rec in cls.RECOMMENDED:
            if tuple(sorted(rec)) == pair:
                return "RECOMMENDED"
                
        for disc in cls.DISCOURAGED:
            if tuple(sorted(disc)) == pair:
                return "DISCOURAGED"
                
        return "NEUTRAL"
