from typing import List, Dict, Any
from src.vendor_ai.orchestration.vendor_multi_agent_coordinator import VendorMultiAgentCoordinator
from src.vendor_ai.orchestration.master_sync_engines import BudgetPropagationEngine, CrossAgentMaterialSynchronizer

class VendorMasterCoordinationService:
    def __init__(self):
        self.coordinator = VendorMultiAgentCoordinator()
        self.budget_engine = BudgetPropagationEngine()
        self.material_sync = CrossAgentMaterialSynchronizer()

    def orchestrate_master(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        return self.coordinator.orchestrate_master_coordination(session_id, context)

    def propagate_budget(self, session_id: str, total: float, allocations: Dict[str, float]) -> Dict[str, Any]:
        return self.budget_engine.propagate_budget_change(session_id, total, allocations).model_dump()

    def sync_material(self, session_id: str, material_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        return self.material_sync.sync_material_state(session_id, material_id, updates)
