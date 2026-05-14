from typing import List
from ..ontology.room_types import RoomType, RoomFunction

class FunctionInference:
    """
    Infers functional semantics from room types.
    """
    
    MAP = {
        RoomType.BEDROOM: [RoomFunction.SLEEPING, RoomFunction.RELAXING, RoomFunction.STORAGE],
        RoomType.MASTER_BEDROOM: [RoomFunction.SLEEPING, RoomFunction.RELAXING, RoomFunction.STORAGE],
        RoomType.LIVING_ROOM: [RoomFunction.SOCIALIZING, RoomFunction.RELAXING],
        RoomType.KITCHEN: [RoomFunction.COOKING, RoomFunction.STORAGE],
        RoomType.MODULAR_KITCHEN: [RoomFunction.COOKING, RoomFunction.STORAGE],
        RoomType.DINING_ROOM: [RoomFunction.DINING, RoomFunction.SOCIALIZING],
        RoomType.TOILET: [RoomFunction.HYGIENE],
        RoomType.POWDER_ROOM: [RoomFunction.HYGIENE],
        RoomType.WALK_IN_WARDROBE: [RoomFunction.STORAGE],
        RoomType.OFFICE_ROOM: [RoomFunction.WORKING],
        RoomType.STUDY_ROOM: [RoomFunction.WORKING, RoomFunction.RELAXING],
        RoomType.UTILITY_AREA: [RoomFunction.UTILITY, RoomFunction.STORAGE],
        RoomType.CORRIDOR: [RoomFunction.CIRCULATION],
        RoomType.FOYER: [RoomFunction.CIRCULATION, RoomFunction.STORAGE]
    }

    def infer_functions(self, room_type: RoomType) -> List[RoomFunction]:
        return self.MAP.get(room_type, [])
