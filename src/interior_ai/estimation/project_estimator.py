from typing import List, Dict, Any
from ..boq.boq_orchestrator import BOQOrchestrator
from ..models.boq_models import BudgetTier, ProjectBOQ

class ProjectEstimator:
    """
    Complete project estimator for full-home interior requirements.
    """
    
    def __init__(self):
        self.orchestrator = BOQOrchestrator()

    def estimate_project(self, project_id: str, rooms_data: List[Dict[str, Any]], tier: BudgetTier) -> ProjectBOQ:
        return self.orchestrator.generate_full_boq(project_id, rooms_data, tier)
