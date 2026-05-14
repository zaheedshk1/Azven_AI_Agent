from typing import List, Dict, Any
from ..models.interior_models import InteriorRoomState

class ComfortScoreEngine:
    """
    Evaluates comfort and ergonomic quality of an interior space.
    """
    
    def calculate_score(self, room_state: InteriorRoomState) -> float:
        score = 70.0 # Base score
        
        # 1. Furniture Density
        area = room_state.area_sqm
        item_count = len(room_state.layout.items)
        density = item_count / area if area > 0 else 0
        
        if density > 0.8: # Too crowded
            score -= (density - 0.8) * 50
        elif density < 0.2: # Too empty
            score -= (0.2 - density) * 20
            
        # 2. Ergonomic Clearances (Symbolic)
        clearance_violations = room_state.metadata.get("clearance_violations", [])
        score -= len(clearance_violations) * 10
        
        # 3. Functional Alignment
        functions = room_state.functions
        activities = room_state.activities
        if len(functions) > 0 and len(activities) > 0:
            score += 10
            
        # 4. Storage Capacity
        has_storage = any("STORAGE" in item.category.upper() or "WARDROBE" in item.element_type.upper() for item in room_state.layout.items)
        if has_storage:
            score += 10
        else:
            score -= 5
            
        return max(0.0, min(100.0, score))
