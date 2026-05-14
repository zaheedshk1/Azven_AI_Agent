from typing import List, Dict, Any
from src.client_ai.memory.models.memory_models import LifestyleMemory, PreferenceSnapshot

class LifestyleEvolutionEngine:
    """Tracks lifestyle changes across projects."""

    def update_lifestyle_memory(self, current_memory: LifestyleMemory, snapshot: PreferenceSnapshot) -> LifestyleMemory:
        if snapshot.key == "HOSTING_FREQUENCY":
            current_memory.hosting_frequency = str(snapshot.value)
        elif snapshot.key == "WORK_FROM_HOME":
            current_memory.work_from_home = bool(snapshot.value)
        elif snapshot.key == "FAMILY_STAGE":
            current_memory.family_lifecycle_stage = str(snapshot.value)
        elif snapshot.key == "WELLNESS_PRIORITY":
            current_memory.wellness_priority = float(snapshot.value)
        elif snapshot.key == "PETS":
            current_memory.pet_friendly = bool(snapshot.value)
            
        return current_memory

    def detect_evolution(self, history: List[Any]) -> List[str]:
        """Detects trends across historical lifestyle snapshots."""
        evolutions = []
        # Logic to compare first project with last project
        if len(history) < 2:
            return ["Insufficient history for evolution tracking"]
            
        first = history[0]
        last = history[-1]
        
        # This is a simplified example of evolution detection
        if first.get("family_stage") != last.get("family_stage"):
            evolutions.append(f"Family evolved from {first.get('family_stage')} to {last.get('family_stage')}")
            
        return evolutions
