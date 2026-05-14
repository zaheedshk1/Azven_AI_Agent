from typing import List, Dict, Any
from src.planning.layout.models.layout_model import LayoutModel
from src.planning.layout.models.efficiency_model import EfficiencyModel

class EfficiencyEngine:
    """
    Evaluates spatial efficiency, circulation waste, and usable area ratio.
    """
    
    def analyze_efficiency(self, layout: LayoutModel) -> EfficiencyModel:
        total_area = layout.total_area if layout.total_area > 0 else sum(r.area for r in layout.rooms) + layout.circulation_area
        
        usable_area = total_area - layout.circulation_area
        ratio = usable_area / total_area if total_area > 0 else 0.0
        
        # Circulation efficiency heuristic
        # High ratio (>0.85) is efficient. Low ratio (<0.7) is wasteful.
        circ_eff = 1.0
        recommendations = []
        waste_zones = []
        
        if ratio < 0.75:
            circ_eff = 0.6
            recommendations.append("Reduce oversized circulation zones to increase usable floor area.")
            waste_zones.append("Primary Circulation")
        elif ratio < 0.85:
            circ_eff = 0.8
            
        # Detect dead spaces (rooms with area but no functional type or very small relative to others)
        for room in layout.rooms:
            if room.area < 2.0 and room.type.upper() not in ["TOILET", "STORAGE"]:
                waste_zones.append(room.room_id)
                recommendations.append(f"Room {room.name} is undersized and may be inefficient space usage.")

        score = (ratio * 0.6) + (circ_eff * 0.4)
        
        return EfficiencyModel(
            usable_area_ratio=round(ratio, 2),
            circulation_efficiency=round(circ_eff, 2),
            waste_zones=waste_zones,
            score=round(score, 2),
            recommendations=recommendations
        )
