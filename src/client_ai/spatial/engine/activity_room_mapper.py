from typing import List, Dict, Any
from src.client_ai.spatial.models.spatial_requirement_models import SpatialZoneType

class ActivityRoomMapper:
    """Maps human activities to room requirements."""

    ACTIVITY_MAP = {
        "COOKING_INTENSIVE": ["KITCHEN", "UTILITY", "PANTRY"],
        "REMOTE_WORK": ["OFFICE", "ACOUSTIC_POD"],
        "SOCIAL_GATHERING": ["LIVING_ROOM", "FORMAL_DINING", "GUEST_LOUNGE"],
        "WELLNESS_ROUTINE": ["YOGA_SPACE", "SPA_BATHROOM"],
        "KIDS_PLAY": ["PLAY_ZONE", "STUDY_AREA"]
    }

    def map_activities_to_rooms(self, activities: List[str]) -> List[str]:
        rooms = []
        for activity in activities:
            if activity in self.ACTIVITY_MAP:
                rooms.extend(self.ACTIVITY_MAP[activity])
        return list(set(rooms))

class AccessibilityEngine:
    """Infers accessibility requirements for spatial planning."""

    def infer_accessibility_constraints(self, family: Dict[str, Any]) -> List[str]:
        constraints = []
        if family.get("has_elderly"):
            constraints.append("WHEELCHAIR_ACCESS")
            constraints.append("GRAB_BAR_PROVISION")
            constraints.append("LEVEL_THRESHOLD")
        if family.get("has_kids"):
            constraints.append("CHILD_SAFE_BALCONY")
            constraints.append("SOFT_CORNER_RADIUS")
        return constraints
