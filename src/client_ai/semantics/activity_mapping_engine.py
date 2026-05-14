from typing import List, Dict, Any
from src.client_ai.models.client_models import ClientProfile, AgeGroup, LifestyleType, PrivacyLevel

class ActivityMappingEngine:
    """Maps client profiles and routines into symbolic activity sets and spatial needs."""

    ACTIVITY_SPATIAL_IMPACT = {
        "COOKING_INTENSIVE": ["Large Modular Kitchen", "Utility Area", "Pantry"],
        "REMOTE_WORK": ["Private Office", "Acoustic Insulation", "Ergonomic Setup"],
        "SOCIAL_GATHERING": ["Open Living", "Formal Dining", "Guest Lounge"],
        "WELLNESS_ROUTINE": ["Yoga Space", "Meditative Zone", "Spa Bathroom"],
        "KIDS_PLAY": ["Safe Zone", "Toy Storage", "Interactive Surfaces"],
        "ELDERLY_CARE": ["Barrier-free Access", "Emergency Alarm Hooks", "Proximity to Caretaker"],
        "GAMING_STREAMING": ["Soundproof Pod", "Specialized Lighting", "High-speed Connectivity"],
        "ART_STUDIO": ["Natural Light focus", "Washable Surfaces", "Vertical Storage"]
    }

    def map_activities(self, profile: ClientProfile, routines: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Maps routines and profile into activities and spatial requirements.
        """
        detected_activities = []
        
        # 1. Profile-based defaults
        if profile.family.has_kids:
            detected_activities.append("KIDS_PLAY")
        if profile.family.has_elderly:
            detected_activities.append("ELDERLY_CARE")
            
        # 2. Lifestyle-based defaults
        if LifestyleType.LUXURY in profile.lifestyle:
            detected_activities.append("SOCIAL_GATHERING")
            detected_activities.append("WELLNESS_ROUTINE")
        if LifestyleType.PRODUCTIVITY in profile.lifestyle:
            detected_activities.append("REMOTE_WORK")

        # 3. Routine-based detection
        for routine in routines:
            activity_type = routine.get("type")
            intensity = routine.get("intensity", 0.5)
            
            if activity_type == "COOKING" and intensity > 0.7:
                detected_activities.append("COOKING_INTENSIVE")
            if activity_type == "WORK" and routine.get("is_remote"):
                detected_activities.append("REMOTE_WORK")
            if activity_type == "GAMING":
                detected_activities.append("GAMING_STREAMING")

        # 4. Generate Spatial Requirements
        spatial_requirements = []
        for activity in set(detected_activities):
            if activity in self.ACTIVITY_SPATIAL_IMPACT:
                spatial_requirements.extend(self.ACTIVITY_SPATIAL_IMPACT[activity])

        return {
            "activities": list(set(detected_activities)),
            "spatial_requirements": list(set(spatial_requirements))
        }
