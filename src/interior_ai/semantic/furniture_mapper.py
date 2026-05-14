from typing import List
from ..ontology.room_types import RoomType
from ..ontology.furniture_types import FurnitureType

class FurnitureMapper:
    """
    Maps required furniture categories to room types.
    """
    
    MAP = {
        RoomType.BEDROOM: [FurnitureType.DOUBLE_BED, FurnitureType.SIDE_TABLE, FurnitureType.WARDROBE],
        RoomType.MASTER_BEDROOM: [FurnitureType.KING_BED, FurnitureType.SIDE_TABLE, FurnitureType.WARDROBE, FurnitureType.DRESSER],
        RoomType.LIVING_ROOM: [FurnitureType.SOFA_3_SEATER, FurnitureType.TV_UNIT, FurnitureType.COFFEE_TABLE, FurnitureType.ARMCHAIR],
        RoomType.DINING_ROOM: [FurnitureType.DINING_TABLE_6, FurnitureType.DINING_CHAIR, FurnitureType.CROCKERY_UNIT],
        RoomType.KITCHEN: [FurnitureType.REFRIGERATOR, FurnitureType.COOKTOP, FurnitureType.SINK, FurnitureType.KITCHEN_CABINET],
        RoomType.TOILET: [FurnitureType.WC, FurnitureType.WASH_BASIN, FurnitureType.SHOWER_UNIT],
        RoomType.OFFICE_ROOM: [FurnitureType.DESK, FurnitureType.OFFICE_CHAIR, FurnitureType.BOOKSHELF]
    }

    def get_required_furniture(self, room_type: RoomType) -> List[FurnitureType]:
        return self.MAP.get(room_type, [])
