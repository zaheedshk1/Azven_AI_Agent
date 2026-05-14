from typing import List, Dict, Any
from ..models.interior_models import InteriorRoomState

class OpennessScoreEngine:
    """
    Evaluates visual and physical openness of an interior space.
    """
    
    def calculate_score(self, room_state: InteriorRoomState) -> float:
        score = 50.0 # Base score
        
        # 1. Circulation width (Symbolic)
        min_path_width = room_state.metadata.get("min_path_width_mm", 900)
        if min_path_width >= 1200:
            score += 20
        elif min_path_width >= 900:
            score += 10
        else:
            score -= 20
            
        # 2. Window/Opening accessibility
        has_blocked_openings = room_state.metadata.get("blocked_openings", False)
        if not has_blocked_openings:
            score += 15
        else:
            score -= 25
            
        # 3. Furniture Height (Symbolic)
        high_furniture_count = sum(1 for item in room_state.layout.items if item.metadata.get("height_mm", 0) > 1800)
        score -= min(20, high_furniture_count * 5) # Too many tall items reduce openness
        
        # 4. Area factor
        if room_state.area_sqm > 40: score += 15
        
        return max(0.0, min(100.0, score))
