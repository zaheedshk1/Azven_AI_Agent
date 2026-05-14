from typing import List, Dict, Any
from src.planning.layout.models.layout_model import LayoutModel
from src.planning.layout.models.ventilation_model import VentilationModel

class VentilationEngine:
    """
    Validates natural ventilation paths and cross-ventilation potential.
    """
    
    def analyze_ventilation(self, layout: LayoutModel) -> VentilationModel:
        total_toilets = len([r for r in layout.rooms if r.type.upper() == "TOILET"])
        ventilated_toilets = len([r for r in layout.rooms if r.type.upper() == "TOILET" and (r.has_exterior_wall or r.has_window)])
        
        toilet_ratio = ventilated_toilets / total_toilets if total_toilets > 0 else 1.0
        
        # Cross ventilation potential: Rooms with opposite exterior wall access
        # For simplicity, we flag rooms that are totally internal as isolated pockets
        isolated_pockets = [r.room_id for r in layout.rooms if not r.has_exterior_wall and r.type.upper() not in ["STORAGE", "CIRCULATION"]]
        
        total_rooms = len(layout.rooms)
        potential = (total_rooms - len(isolated_pockets)) / total_rooms if total_rooms > 0 else 0.0
        
        score = (potential * 0.6) + (toilet_ratio * 0.4)
        
        recommendations = []
        if toilet_ratio < 1.0:
            recommendations.append("Provide mechanical or natural ventilation shafts for internal toilets.")
        if len(isolated_pockets) > 0:
            recommendations.append("Improve cross-ventilation by repositioning internal rooms or adding light wells/ducts.")

        return VentilationModel(
            cross_ventilation_potential=round(potential, 2),
            isolated_pockets=isolated_pockets,
            ventilated_toilets_ratio=round(toilet_ratio, 2),
            score=round(score, 2),
            recommendations=recommendations
        )
