from typing import List, Dict, Any
from src.vendor_ai.coordination.procurement_coordination_engine import VendorCommunicationEngine, ProcurementCoordinationEngine
from src.vendor_ai.coordination.delivery_synchronization_engine import DeliverySynchronizationEngine, VendorSchedulingEngine, CoordinationConflictEngine
from src.vendor_ai.coordination.procurement_execution_engine import InstallationCoordinationEngine, SiteReadinessEngine, DelayRiskEngine, ProcurementEscalationEngine
from src.vendor_ai.coordination.models.coordination_models import CollaborationTrace
import uuid

class VendorCollaborationOrchestrator:
    def __init__(self):
        self.comm_engine = VendorCommunicationEngine()
        self.coord_engine = ProcurementCoordinationEngine()
        self.delivery_engine = DeliverySynchronizationEngine()
        self.scheduling_engine = VendorSchedulingEngine()
        self.conflict_engine = CoordinationConflictEngine()
        self.install_engine = InstallationCoordinationEngine()
        self.readiness_engine = SiteReadinessEngine()
        self.risk_engine = DelayRiskEngine()
        self.escalation_engine = ProcurementEscalationEngine()

    def orchestrate_collaboration(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main entry point for orchestrating full vendor collaboration and operational coordination.
        """
        items = context.get("items", [])
        site_status = context.get("site_status", {})
        logic = ["Starting full Vendor Collaboration & Coordination Orchestration."]
        
        # 1. High-Level Coordination
        coord_result = self.coord_engine.coordinate_workflow(session_id, items)
        logic.append("Completed high-level procurement coordination steps.")
        
        # 2. Site Readiness
        categories = list(set([i.get("category") for i in items]))
        readiness = self.readiness_engine.verify_readiness(context.get("site_id", "S1"), categories, site_status)
        logic.append(f"Verified site readiness for {len(categories)} categories. Status: {readiness.is_ready}")
        
        # 3. Delivery Synchronization & Scheduling
        delivery_slots = self.delivery_engine.synchronize_delivery(session_id, items)
        scheduling_result = self.scheduling_engine.schedule_slots(session_id, delivery_slots)
        logic.append(f"Scheduled {len(delivery_slots)} delivery slots.")
        
        # 4. Conflict Detection
        conflicts = self.conflict_engine.detect_conflicts(session_id, delivery_slots)
        if conflicts:
            logic.append(f"Detected {len(conflicts)} operational coordination conflicts.")
            
        # 5. Installation Coordination
        install_tasks = self.install_engine.coordinate_installations(session_id, items)
        logic.append(f"Generated {len(install_tasks)} installation contractor tasks.")
        
        # 6. Final Collaboration Trace
        trace = CollaborationTrace(
            id=f"COLLAB_ORCH_{uuid.uuid4().hex[:6]}",
            session_id=session_id,
            involved_partners=["Vendor", "Transport", "Contractor", "Site_Manager"],
            action="FULL_ORCHESTRATION",
            logic_chain=logic
        )
        
        return {
            "session_id": session_id,
            "coordination": coord_result,
            "site_readiness": readiness.model_dump(),
            "scheduling": scheduling_result,
            "conflicts": conflicts,
            "installations": [t.model_dump() for t in install_tasks],
            "collaboration_trace": trace.model_dump(),
            "status": "SUCCESS"
        }
