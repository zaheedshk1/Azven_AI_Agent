from typing import List, Dict, Any
from src.planning.engine.planning_orchestrator import PlanningOrchestrator
from src.planning.models.room_model import Room

class SpacePlanner:
    """
    Agent responsible for analyzing and recommending spatial organization.
    """
    
    def __init__(self):
        self.orchestrator = PlanningOrchestrator()

    def analyze_spatial_configuration(self, project_id: str, rooms_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Parses room data and performs spatial analysis.
        """
        rooms = [Room(**r) for r in rooms_data]
        result = self.orchestrator.analyze_plan(project_id, rooms)
        return result.model_dump()

    def get_zoning_report(self, rooms_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Provides a detailed report on functional zoning.
        """
        rooms = [Room(**r) for r in rooms_data]
        zones = self.orchestrator.zoning_engine.classify_rooms(rooms)
        violations = self.orchestrator.zoning_engine.evaluate_zoning(rooms)
        return {
            "zones": [z.model_dump() for z in zones],
            "violations": violations
        }
