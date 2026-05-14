from typing import List, Dict, Any
from src.planning.layout.models.layout_model import LayoutModel
from src.planning.layout.models.flow_model import FlowModel, FlowAnalysis

class FlowEngine:
    """
    Analyzes functional movement patterns and circulation conflicts.
    """
    
    def analyze_flow(self, layout: LayoutModel) -> FlowModel:
        room_map = {r.room_id: r for r in layout.rooms}
        analyses = []
        
        # 1. Kitchen -> Dining Flow
        kitchens = [r for r in layout.rooms if r.type.upper() == "KITCHEN"]
        dinings = [r for r in layout.rooms if r.type.upper() == "DINING"]
        
        for k in kitchens:
            for d in dinings:
                is_adj = d.room_id in k.adjacencies
                score = 1.0 if is_adj else 0.3
                reasoning = "Direct connection for efficient meal service." if is_adj else "Kitchen is distant from dining; inefficient flow."
                conflicts = [] if is_adj else ["Long service path"]
                
                analyses.append(FlowAnalysis(
                    path_name="Kitchen to Dining",
                    nodes=[k.room_id, d.room_id],
                    efficiency_score=score,
                    conflicts=conflicts,
                    reasoning=reasoning
                ))

        # 2. Public to Private Flow
        living_rooms = [r for r in layout.rooms if r.type.upper() == "LIVING"]
        bedrooms = [r for r in layout.rooms if r.type.upper() == "BEDROOM"]
        
        for l in living_rooms:
            for b in bedrooms:
                # Direct adjacency between living and bedroom can disrupt privacy
                is_adj = b.room_id in l.adjacencies
                score = 0.5 if is_adj else 0.9
                reasoning = "Direct adjacency between living and bedroom may disrupt acoustic privacy." if is_adj else "Good separation between public and private zones."
                conflicts = ["Privacy disruption"] if is_adj else []
                
                analyses.append(FlowAnalysis(
                    path_name="Living to Bedroom",
                    nodes=[l.room_id, b.room_id],
                    efficiency_score=score,
                    conflicts=conflicts,
                    reasoning=reasoning
                ))

        overall_score = sum(a.efficiency_score for a in analyses) / len(analyses) if analyses else 0.0
        
        return FlowModel(
            overall_flow_score=round(overall_score, 2),
            analyses=analyses
        )
