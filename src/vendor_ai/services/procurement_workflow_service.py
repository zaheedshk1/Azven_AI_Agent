from typing import List, Dict, Any
from src.vendor_ai.orchestration.workflow_orchestrator import WorkflowOrchestrator
from src.vendor_ai.workflows.procurement_workflow_engine import ProcurementWorkflowEngine
from src.vendor_ai.workflows.delay_impact_engine import DelayImpactEngine
from src.vendor_ai.coordination.vendor_coordination_engine import VendorCoordinationEngine

class ProcurementWorkflowService:
    def __init__(self):
        self.orchestrator = WorkflowOrchestrator()
        self.workflow_engine = ProcurementWorkflowEngine()
        self.delay_engine = DelayImpactEngine()
        self.coordination_engine = VendorCoordinationEngine()

    def analyze_full_workflow(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return self.orchestrator.orchestrate_procurement_workflow(context)

    def get_dependencies(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.workflow_engine.analyze_procurement_workflow(items)

    def analyze_delay(self, delayed_item_id: str, delay_days: int, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        workflow = self.workflow_engine.analyze_procurement_workflow(items)
        # Convert dict back to DeliveryDependency objects if needed, but DelayImpactEngine takes them
        from src.vendor_ai.models.vendor_models import DeliveryDependency
        deps = [DeliveryDependency(**d) for d in workflow.get("dependencies", [])]
        return self.delay_engine.analyze_delay_impact(delayed_item_id, delay_days, deps)

    def coordinate_logistics(self, vendors: List[Dict[str, Any]], schedule: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.coordination_engine.coordinate_vendors(vendors, schedule)
