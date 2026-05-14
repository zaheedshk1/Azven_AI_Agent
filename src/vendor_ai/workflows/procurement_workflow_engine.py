from typing import List, Dict, Any
from src.vendor_ai.workflows.workflow_trace_engine import WorkflowTraceEngine
from src.vendor_ai.workflows.lead_time_forecast_engine import LeadTimeForecastEngine
from src.vendor_ai.workflows.delivery_dependency_engine import DeliveryDependencyEngine

class ProcurementWorkflowEngine:
    def __init__(self):
        self.trace_engine = WorkflowTraceEngine()
        self.lead_time_engine = LeadTimeForecastEngine()
        self.dependency_engine = DeliveryDependencyEngine()

    def analyze_procurement_workflow(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyzes the full procurement workflow for a set of items.
        """
        logic = ["Initiating procurement workflow analysis."]
        
        results = []
        for item in items:
            lead_time = self.lead_time_engine.forecast_lead_time(item)
            results.append({
                "item_id": item.get("id"),
                "lead_time": lead_time.dict()
            })
            
        logic.append(f"Forecasted lead times for {len(items)} items.")
        
        dependencies = self.dependency_engine.identify_dependencies(items)
        logic.append(f"Identified {len(dependencies)} workflow dependencies.")
        
        trace = self.trace_engine.generate_trace(
            "WORKFLOW_ANALYSIS",
            logic,
            [f"{d.item_id}->{d.dependent_on_item_id}" for d in dependencies]
        )
        
        return {
            "item_analysis": results,
            "dependencies": [d.dict() for d in dependencies],
            "workflow_trace": trace,
            "status": "SUCCESS"
        }
