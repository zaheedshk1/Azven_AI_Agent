from typing import List, Dict, Any
from src.planning.layout.models.layout_model import LayoutModel
from src.planning.layout.models.daylight_model import DaylightModel

class DaylightEngine:
    """
    Evaluates daylight access based on room positioning and exterior wall access.
    """
    
    def analyze_daylight(self, layout: LayoutModel) -> DaylightModel:
        total_rooms = len(layout.rooms)
        lit_rooms = [r for r in layout.rooms if r.has_exterior_wall or r.has_window]
        dark_rooms = [r.room_id for r in layout.rooms if not (r.has_exterior_wall or r.has_window)]
        
        ratio = len(lit_rooms) / total_rooms if total_rooms > 0 else 0.0
        
        # Priority rooms that MUST have daylight
        priority_types = ["BEDROOM", "LIVING", "DINING", "KITCHEN"]
        reasoning = []
        
        for r in layout.rooms:
            if r.type.upper() in priority_types and r.room_id in dark_rooms:
                reasoning.append(f"Critical: {r.name} ({r.type}) lacks natural light access.")
            elif r.room_id in dark_rooms:
                reasoning.append(f"Warning: {r.name} ({r.type}) is an internal dark space.")

        # Exterior wall access score
        ext_access = len([r for r in layout.rooms if r.has_exterior_wall]) / total_rooms if total_rooms > 0 else 0.0
        
        score = (ratio * 0.7) + (ext_access * 0.3)
        
        return DaylightModel(
            lit_rooms_ratio=round(ratio, 2),
            dark_rooms=dark_rooms,
            exterior_access_score=round(ext_access, 2),
            score=round(score, 2),
            reasoning=reasoning
        )
