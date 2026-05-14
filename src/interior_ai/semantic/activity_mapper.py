from typing import List
from ..ontology.room_types import RoomType
from ..ontology.activity_types import ActivityType

class ActivityMapper:
    """
    Maps human activities to specific room types.
    """
    
    MAP = {
        RoomType.BEDROOM: [ActivityType.SLEEPING, ActivityType.RELAXING, ActivityType.STORING_CLOTHES, ActivityType.READING],
        RoomType.MASTER_BEDROOM: [ActivityType.SLEEPING, ActivityType.RELAXING, ActivityType.STORING_CLOTHES, ActivityType.READING, ActivityType.GROOMING],
        RoomType.KITCHEN: [ActivityType.COOKING, ActivityType.WASHING_DISHES, ActivityType.PREPARING_FOOD],
        RoomType.LIVING_ROOM: [ActivityType.WATCHING_TV, ActivityType.CONVERSING, ActivityType.RELAXING, ActivityType.READING],
        RoomType.DINING_ROOM: [ActivityType.EATING, ActivityType.CONVERSING],
        RoomType.TOILET: [ActivityType.TOILETING, ActivityType.SHOWERING, ActivityType.GROOMING],
        RoomType.OFFICE_ROOM: [ActivityType.WORKING_LAPTOP, ActivityType.READING],
        RoomType.UTILITY_AREA: [ActivityType.LAUNDRY, ActivityType.STORING_CLOTHES],
        RoomType.CORRIDOR: [ActivityType.CIRCULATING]
    }

    def get_activities(self, room_type: RoomType) -> List[ActivityType]:
        return self.MAP.get(room_type, [])
