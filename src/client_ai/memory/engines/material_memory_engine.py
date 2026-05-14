from typing import List, Dict, Any
from src.client_ai.memory.models.memory_models import MaterialMemory, PreferenceSnapshot, PreferenceSignal

class MaterialMemoryEngine:
    """Tracks and updates material preferences over time."""

    def update_material_memory(self, current_memory: MaterialMemory, snapshot: PreferenceSnapshot) -> MaterialMemory:
        material_name = snapshot.key
        
        if snapshot.signal == PreferenceSignal.POSITIVE:
            current_score = current_memory.preferred_materials.get(material_name, 0.0)
            relevance = snapshot.confidence * 0.15
            current_memory.preferred_materials[material_name] = min(1.0, current_score + (1.0 - current_score) * relevance)
            
            if material_name in current_memory.rejected_materials:
                current_memory.rejected_materials.remove(material_name)
        
        elif snapshot.signal == PreferenceSignal.NEGATIVE:
            if material_name not in current_memory.rejected_materials:
                current_memory.rejected_materials.append(material_name)
            
            if material_name in current_memory.preferred_materials:
                del current_memory.preferred_materials[material_name]

        # Handle finish preferences if in context
        if "finish" in snapshot.context:
            finish = snapshot.context["finish"]
            current_f_score = current_memory.finish_preferences.get(finish, 0.0)
            current_memory.finish_preferences[finish] = min(1.0, current_f_score + 0.1 * snapshot.confidence)

        return current_memory

    def rank_materials(self, memory: MaterialMemory) -> List[str]:
        """Returns materials ranked by preference score."""
        return [m for m, s in sorted(memory.preferred_materials.items(), key=lambda x: x[1], reverse=True)]
