from typing import List, Dict, Any
from ..boq.boq_orchestrator import BOQOrchestrator
from ..models.boq_models import BudgetTier, RoomBOQ

class RoomEstimator:
    """
    High-level estimator for single room interior costs and quantities.
    """
    
    def __init__(self):
        self.orchestrator = BOQOrchestrator()

    def estimate_room(self, room_data: Dict[str, Any], tier: BudgetTier) -> RoomBOQ:
        project_boq = self.orchestrator.generate_full_boq("TEMP", [room_data], tier)
        return project_boq.rooms[0]
