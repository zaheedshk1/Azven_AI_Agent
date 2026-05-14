from typing import List, Dict, Any
from ..models.furniture_models import FurnitureItem, FurnitureLayoutSuggestion
from .clearance_engine import ClearanceEngine
from shapely.geometry import Polygon

class LayoutOptimizer:
    """
    Optimizes furniture placement for better circulation and usability.
    """
    
    def __init__(self):
        self.clearance_engine = ClearanceEngine()

    def suggest_improvements(self, items: List[FurnitureItem], room_polygon: Polygon) -> List[FurnitureLayoutSuggestion]:
        suggestions = []
        
        for item in items:
            # Simple optimization: if item is colliding or has clearance issues, 
            # suggest moving it away from the center of the conflict.
            # (Simplified logic for Phase 24.2)
            
            poly = self.clearance_engine.calculate_furniture_polygon(item.position, item.dimensions)
            if self.clearance_engine.check_boundary_collision(poly, room_polygon):
                # Suggest moving towards center of room
                room_center = room_polygon.centroid
                new_pos = [room_center.x, room_center.y, item.position[2]]
                
                suggestions.append(FurnitureLayoutSuggestion(
                    suggestion_id=f"SUG_{item.item_id}_MOVE",
                    item_id=item.item_id,
                    original_position=item.position,
                    suggested_position=new_pos,
                    reasoning=["Furniture is outside room boundaries", "Relocated to central available zone"],
                    improvement_score=0.9
                ))
                
        return suggestions
