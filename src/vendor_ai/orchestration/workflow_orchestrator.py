from typing import List, Dict, Any
from src.vendor_ai.workflows.procurement_workflow_engine import ProcurementWorkflowEngine
from src.vendor_ai.coordination.vendor_coordination_engine import VendorCoordinationEngine
from src.vendor_ai.workflows.installation_readiness_engine import InstallationReadinessEngine
from src.vendor_ai.workflows.procurement_risk_engine import ProcurementRiskEngine
from src.vendor_ai.workflows.delay_impact_engine import DelayImpactEngine
from src.vendor_ai.workflows.workflow_trace_engine import WorkflowTraceEngine

class WorkflowOrchestrator:
    def __init__(self):
        self.workflow_engine = ProcurementWorkflowEngine()
        self.coordination_engine = VendorCoordinationEngine()
        self.readiness_engine = InstallationReadinessEngine()
        self.risk_engine = ProcurementRiskEngine()
        self.delay_engine = DelayImpactEngine()
        self.trace_engine = WorkflowTraceEngine()

    def orchestrate_procurement_workflow(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main entry point for orchestrating full procurement workflow intelligence.
        """
        items = context.get("items", [])
        site_status = context.get("site_status", {})
        logic = ["Starting full procurement workflow orchestration."]
        
        # 1. Analyze Workflow & Dependencies
        workflow_analysis = self.workflow_engine.analyze_procurement_workflow(items)
        logic.append("Completed base workflow and dependency analysis.")
        
        # 2. Check Installation Readiness
        readiness_reports = []
        for item in items:
            report = self.readiness_engine.check_readiness(item, site_status)
            readiness_reports.append(report.dict())
        logic.append(f"Validated installation readiness for {len(items)} items.")
        
        # 3. Risk Detection
        all_risks = []
        for item_analysis in workflow_analysis.get("item_analysis", []):
            item_id = item_analysis["item_id"]
            item = next(i for i in items if i["id"] == item_id)
            risks = self.risk_engine.detect_risks(item, item_analysis["lead_time"])
            all_risks.extend([r.dict() for r in risks])
        logic.append(f"Identified {len(all_risks)} procurement risks.")
        
        # 4. Final Trace
        trace = self.trace_engine.generate_trace(
            "FULL_ORCHESTRATION",
            logic,
            dependencies=[f"{d['item_id']}->{d['dependent_on_item_id']}" for d in workflow_analysis.get("dependencies", [])],
            risks=[r["risk_type"] for r in all_risks]
        )
        
        return {
            "workflow_analysis": workflow_analysis,
            "readiness_reports": readiness_reports,
            "risks": all_risks,
            "orchestration_trace": trace,
            "status": "SUCCESS"
        }
