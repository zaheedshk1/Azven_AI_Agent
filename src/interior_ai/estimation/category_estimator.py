from typing import List, Dict, Any
from ..boq.boq_orchestrator import BOQOrchestrator
from ..models.boq_models import BudgetTier

class CategoryEstimator:
    """
    Estimates project costs broken down by category (Flooring, Painting, etc.).
    """
    
    def __init__(self):
        self.orchestrator = BOQOrchestrator()

    def estimate_by_category(self, rooms_data: List[Dict[str, Any]], tier: BudgetTier) -> Dict[str, float]:
        project_boq = self.orchestrator.generate_full_boq("TEMP", rooms_data, tier)
        return project_boq.category_totals
