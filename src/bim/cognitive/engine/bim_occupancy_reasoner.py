from typing import List, Dict, Any
from ..models.cognitive_models import BIMOccupancyIntelligence

class BIMOccupancyReasoner:
    """
    Reasons about building-wide occupancy and evacuation intelligence.
    """
    def analyze_occupancy(self, context: Dict[str, Any]) -> BIMOccupancyIntelligence:
        occupancy_type = context.get("occupancy", "RESIDENTIAL").upper()
        area = context.get("total_area", 1000)
        
        # Deterministic logic
        density = "LOW"
        if occupancy_type == "PUBLIC_ASSEMBLY":
            density = "HIGH"
        elif occupancy_type == "COMMERCIAL":
            density = "MEDIUM"
            
        evacuation = "ADEQUATE"
        if density == "HIGH" and context.get("exit_count", 1) < 2:
            evacuation = "INSUFFICIENT"
            
        pressure = "NORMAL"
        if density == "HIGH" and context.get("corridor_width", 1200) < 1500:
            pressure = "HIGH"
            
        vt_status = "OPTIMIZED"
        if context.get("floors", 1) > 10 and context.get("lift_count", 0) < 2:
            vt_status = "STRESSED"

        recs = []
        if evacuation == "INSUFFICIENT":
            recs.append("Add emergency exit routes.")
        if pressure == "HIGH":
            recs.append("Widen primary circulation corridors.")
        if vt_status == "STRESSED":
            recs.append("Increase vertical transportation capacity.")

        return BIMOccupancyIntelligence(
            occupant_density=density,
            evacuation_adequacy=evacuation,
            circulation_pressure=pressure,
            vertical_transport_status=vt_status,
            recommendations=recs
        )
