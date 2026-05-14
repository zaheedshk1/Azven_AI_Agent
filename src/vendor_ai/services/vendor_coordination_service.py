from typing import List, Dict, Any
from src.vendor_ai.orchestration.vendor_coordination_orchestrator import VendorCoordinationOrchestrator
from src.vendor_ai.coordination.synchronization_engine import ProcurementSynchronizationEngine
from src.vendor_ai.coordination.vendor_optimization_engine import VendorOptimizationEngine
from src.vendor_ai.coordination.procurement_decision_engine import ProcurementDecisionEngine

class VendorCoordinationService:
    def __init__(self):
        self.orchestrator = VendorCoordinationOrchestrator()
        self.sync_engine = ProcurementSynchronizationEngine()
        self.opt_engine = VendorOptimizationEngine()
        self.decision_engine = ProcurementDecisionEngine()

    def orchestrate_full_coordination(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        return self.orchestrator.orchestrate_coordination(session_id, context)

    def synchronize_state(self, session_id: str, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.sync_engine.synchronize_procurement_state(session_id, items)

    def optimize_procurement(self, session_id: str, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.opt_engine.optimize_procurement(session_id, items)

    def get_consensus(self, item_id: str, feedback: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        return self.decision_engine.generate_consensus(item_id, feedback).model_dump()
