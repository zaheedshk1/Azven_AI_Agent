from typing import List, Dict, Any
from ..models.emotional_models import WellnessPreference

class WellnessPreferenceEngine:
    def __init__(self):
        pass

    def infer_wellness(self, client_input: str, health_data: Dict[str, Any]) -> WellnessPreference:
        """
        Infers wellness priorities from language and health-related preferences.
        """
        text = client_input.lower()
        priorities = []
        
        # 1. Daylight & Nature
        if any(w in text for w in ["nature", "natural", "light", "green", "plants", "sunlight", "daylight"]):
            priorities.append("Biophilia")
            priorities.append("Natural Light")
            
        # 2. Sleep & Relaxation
        if any(w in text for w in ["sleep", "relax", "calm", "rest"]):
            priorities.append("Acoustic Privacy")
            priorities.append("Circadian Lighting")
            
        # 3. Physical Wellness
        if any(w in text for w in ["yoga", "exercise", "meditation", "gym"]):
            priorities.append("Physical Space for Activity")
            
        return WellnessPreference(
            priorities=list(set(priorities)) if priorities else ["General Wellness"],
            biophilic_intensity=0.8 if "Biophilia" in priorities else 0.4,
            sleep_quality_focus="sleep" in text or health_data.get("sleep_priority", False),
            meditation_needs="meditation" in text or "yoga" in text,
            stress_reduction_priority=0.9 if "stress" in text or "relax" in text else 0.5
        )
