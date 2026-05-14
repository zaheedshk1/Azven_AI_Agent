from typing import List, Dict, Any
from ..models.interior_models import InteriorRoomState

class AmbienceScoreEngine:
    """
    Evaluates the mood, atmosphere, and lighting balance of an interior space.
    """
    
    def calculate_score(self, room_state: InteriorRoomState) -> float:
        score = 60.0 # Base score
        
        # 1. Lighting Balance
        lighting = room_state.metadata.get("lighting", {})
        has_ambient = lighting.get("has_ambient", True)
        has_task = lighting.get("has_task", False)
        has_accent = lighting.get("has_accent", False)
        
        if has_ambient and has_task and has_accent:
            score += 20
        elif has_ambient and (has_task or has_accent):
            score += 10
            
        # 2. Color Coordination (Symbolic)
        color_palette = room_state.metadata.get("colors", [])
        if 2 <= len(color_palette) <= 4: # Optimal palette size
            score += 10
        elif len(color_palette) > 5: # Too many colors
            score -= 10
            
        # 3. Theme Consistency
        theme = room_state.metadata.get("theme_id", "GENERAL")
        if theme != "GENERAL":
            score += 10
            
        return max(0.0, min(100.0, score))
