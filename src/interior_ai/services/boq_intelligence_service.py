from typing import List, Dict, Any, Optional
from ..boq.boq_engine import BOQEngine
from ..boq.cost_optimizer import CostOptimizer
from ..boq.package_generator import PackageGenerator
from ..boq.material_takeoff import MaterialTakeoffEngine
from ..boq.boq_orchestrator import BOQOrchestrator
from ..boq.furniture_quantity_engine import FurnitureQuantityEngine
from ..boq.ceiling_quantity_engine import CeilingQuantityEngine
from ..boq.paint_estimation_engine import PaintEstimationEngine
from ..boq.lighting_quantity_engine import LightingQuantityEngine
from ..models.boq_models import ProjectBOQ, BudgetTier

class BOQIntelligenceService:
    """
    Orchestrator for Interior BOQ & Cost Intelligence.
    """
    
    def __init__(self):
        self.engine = BOQEngine()
        self.optimizer = CostOptimizer()
        self.packages = PackageGenerator()
        self.takeoff = MaterialTakeoffEngine()
        self.orchestrator = BOQOrchestrator()
        self.furniture_q = FurnitureQuantityEngine()
        self.ceiling_q = CeilingQuantityEngine()
        self.paint_q = PaintEstimationEngine()
        self.lighting_q = LightingQuantityEngine()

    def generate_boq(self, project_id: str, rooms_data: List[Dict[str, Any]], budget_tier: BudgetTier) -> ProjectBOQ:
        # Using the advanced orchestrator for Phase 24.7
        return self.orchestrator.generate_full_boq(project_id, rooms_data, budget_tier)

    def get_optimizations(self, budget_tier: BudgetTier) -> List[Dict[str, Any]]:
        suggestions = self.optimizer.suggest_optimizations(budget_tier)
        return [s.dict() for s in suggestions]

    def get_package(self, room_type: str, budget_tier: BudgetTier) -> Dict[str, Any]:
        return self.packages.generate_room_package(room_type, budget_tier)

    def get_material_takeoff(self, room_id: str, area: float, perimeter: float) -> Dict[str, Any]:
        report = self.takeoff.generate_room_takeoff(room_id, area, perimeter)
        return report.dict()

    def get_furniture_boq(self, item_type: str, dimensions: Dict[str, float]) -> List[Dict[str, Any]]:
        results = self.furniture_q.estimate_item_quantities(item_type, dimensions)
        return [r.dict() for r in results]

    def get_ceiling_boq(self, area: float, perimeter: float) -> List[Dict[str, Any]]:
        results = self.ceiling_q.estimate_ceiling_boq(area, perimeter)
        return [r.dict() for r in results]

    def get_paint_boq(self, area: float) -> List[Dict[str, Any]]:
        results = self.paint_q.estimate_paint_boq(area)
        return [r.dict() for r in results]

    def get_lighting_boq(self, area: float, perimeter: float) -> List[Dict[str, Any]]:
        results = self.lighting_q.estimate_lighting_boq(area, perimeter)
        return [r.dict() for r in results]
