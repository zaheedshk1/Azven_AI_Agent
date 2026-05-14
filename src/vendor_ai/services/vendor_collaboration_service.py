from typing import List, Dict, Any
from src.vendor_ai.orchestration.vendor_collaboration_orchestrator import VendorCollaborationOrchestrator
from src.vendor_ai.coordination.procurement_execution_engine import SiteReadinessEngine, ProcurementEscalationEngine, DelayRiskEngine

class VendorCollaborationService:
    def __init__(self):
        self.orchestrator = VendorCollaborationOrchestrator()
        self.readiness_engine = SiteReadinessEngine()
        self.escalation_engine = ProcurementEscalationEngine()
        self.risk_engine = DelayRiskEngine()

    def orchestrate_collaboration(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        return self.orchestrator.orchestrate_collaboration(session_id, context)

    def check_site_readiness(self, site_id: str, categories: List[str], site_status: Dict[str, Any]) -> Dict[str, Any]:
        return self.readiness_engine.verify_readiness(site_id, categories, site_status).model_dump()

    def trigger_escalation(self, session_id: str, reason: str, severity: str, impacted_items: List[str]) -> Dict[str, Any]:
        return self.escalation_engine.trigger_escalation(session_id, reason, severity, impacted_items).model_dump()

    def analyze_risks(self, session_id: str, items: List[Dict[str, Any]], lead_times: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return self.risk_engine.analyze_operational_risks(session_id, items, lead_times)
