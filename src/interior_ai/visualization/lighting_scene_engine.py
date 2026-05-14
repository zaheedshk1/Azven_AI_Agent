from typing import List, Dict, Any
from ..models.visualization_models import LightingScene

class LightingSceneEngine:
    """
    Builds lighting recommendations and mood logic for interior visualization.
    """
    
    def generate_lighting_scenes(self, room_type: str, style_name: str) -> List[LightingScene]:
        scenes = []
        
        # 1. Evening Relaxation Scene
        scenes.append(LightingScene(
            scene_name="Evening Relaxation",
            ambient_intensity="Low",
            accent_focus=["Warm Floor Lamp", "Hidden Cove Lighting"],
            cove_usage=True,
            mood_description="Soft, warm ambiance optimized for relaxation and visual comfort."
        ))
        
        # 2. Bright & Vibrant Scene
        scenes.append(LightingScene(
            scene_name="Vibrant Day",
            ambient_intensity="High",
            accent_focus=["Recessed Downlights", "Natural Window Light"],
            cove_usage=False,
            mood_description="Clear and energetic lighting for daytime activities and maximum visibility."
        ))
        
        # 3. Luxury Gala Scene (If Luxury Style)
        if style_name.upper() == "LUXURY":
            scenes.append(LightingScene(
                scene_name="Luxury Gala",
                ambient_intensity="Medium",
                accent_focus=["Crystal Chandelier", "Wall Sconces", "Art Spotlights"],
                cove_usage=True,
                mood_description="Dramatic lighting layers that highlight premium materials and focal points."
            ))
            
        return scenes

    def get_lighting_hierarchy(self, room_type: str) -> List[str]:
        hierarchy = ["Ambient (Main Layer)", "Task (Functional)", "Accent (Decorative)"]
        if "LIVING" in room_type.upper():
            hierarchy.append("Focal TV Wall lighting")
        elif "BEDROOM" in room_type.upper():
            hierarchy.append("Bedside task lighting")
        return hierarchy
