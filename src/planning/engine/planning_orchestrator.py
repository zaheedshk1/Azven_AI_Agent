from typing import List, Dict, Any
from src.planning.models.room_model import Room, ZoneType
from src.planning.models.planning_result_model import PlanningResult
from src.planning.engine.adjacency_engine import AdjacencyEngine
from src.planning.engine.zoning_engine import ZoningEngine
from src.planning.engine.circulation_engine import CirculationEngine

class PlanningOrchestrator:
    """
    Orchestrates the planning analysis by coordinating specialized engines.
    """
    
    def __init__(self):
        self.adjacency_engine = AdjacencyEngine()
        self.zoning_engine = ZoningEngine()
        self.circulation_engine = CirculationEngine()

    def analyze_plan(self, project_id: str, rooms: List[Room]) -> PlanningResult:
        """
        Runs a full suite of planning analyses on the provided rooms.
        """
        # 1. Classify Zones
        zones = self.zoning_engine.classify_rooms(rooms)
        
        # 2. Evaluate Adjacencies
        adj_violations = self.adjacency_engine.evaluate_adjacencies(rooms)
        
        # 3. Evaluate Zoning Transitions
        zone_violations = self.zoning_engine.evaluate_zoning(rooms)
        
        # 4. Analyze Circulation
        circulation = self.circulation_engine.analyze_circulation(rooms)
        
        # 5. Collect Recommendations
        recommendations = self.adjacency_engine.get_recommendations(rooms)
        if circulation.bottlenecks:
            recommendations.extend([f"Fix circulation bottleneck: {b}" for b in circulation.bottlenecks])
            
        # 6. Calculate Score
        total_violations = len(adj_violations) + len(zone_violations)
        base_score = 1.0 - (total_violations * 0.1)
        final_score = max(0.0, base_score * circulation.accessibility_score)

        return PlanningResult(
            project_id=project_id,
            rooms=rooms,
            zones=zones,
            circulation=circulation,
            violations=adj_violations + zone_violations,
            recommendations=recommendations,
            score=round(final_score, 2)
        )
