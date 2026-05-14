import pytest
from src.vendor_ai.orchestration.vendor_collaboration_orchestrator import VendorCollaborationOrchestrator
from src.vendor_ai.coordination.procurement_coordination_engine import VendorCommunicationEngine, ProcurementCoordinationEngine
from src.vendor_ai.coordination.delivery_synchronization_engine import DeliverySynchronizationEngine, CoordinationConflictEngine
from src.vendor_ai.coordination.procurement_execution_engine import SiteReadinessEngine, ProcurementEscalationEngine

def test_vendor_communication():
    engine = VendorCommunicationEngine()
    trace = engine.notify_partner("sess1", "VENDOR1", "TRANSPORT1", "DELAY_NOTICE", "Delivery delayed by 2 days.")
    assert "VENDOR1" in trace.involved_partners
    assert "TRANSPORT1" in trace.involved_partners
    assert trace.action == "COMMUNICATION_DELAY_NOTICE"

def test_procurement_coordination_workflow():
    engine = ProcurementCoordinationEngine()
    items = [{"id": "M1", "category": "MARBLE"}]
    result = engine.coordinate_workflow("sess1", items)
    assert result["status"] == "SUCCESS"
    assert result["coordination_steps"][0]["partner"] == "FABRICATOR"

def test_site_readiness_verification():
    engine = SiteReadinessEngine()
    # Case 1: Blocker
    status = {"painting_done": False}
    report = engine.verify_readiness("S1", ["FURNITURE"], status)
    assert report.is_ready is False
    assert "Painting not completed" in report.blockers[0]
    
    # Case 2: Ready
    status = {"painting_done": True}
    report = engine.verify_readiness("S1", ["FURNITURE"], status)
    assert report.is_ready is True

def test_operational_conflict_detection():
    engine = CoordinationConflictEngine()
    from src.vendor_ai.coordination.models.coordination_models import DeliverySlot
    slots = [
        DeliverySlot(item_id="I1", vendor_id="V1", transport_partner="T1", scheduled_time="10:00", unloading_window_minutes=60),
        DeliverySlot(item_id="I2", vendor_id="V2", transport_partner="T2", scheduled_time="10:00", unloading_window_minutes=60)
    ]
    conflicts = engine.detect_conflicts("sess1", slots)
    assert len(conflicts) == 1
    assert conflicts[0]["type"] == "SIMULTANEOUS_UNLOADING_CONFLICT"

def test_procurement_escalation():
    engine = ProcurementEscalationEngine()
    esc = engine.trigger_escalation("sess1", "Critical delay in marble arrival", "CRITICAL", ["FLOORING_START"])
    assert esc.severity == "CRITICAL"
    assert esc.assigned_to == "PROCUREMENT_MANAGER"

def test_full_collaboration_orchestration():
    orchestrator = VendorCollaborationOrchestrator()
    context = {
        "items": [
            {"id": "I1", "category": "FURNITURE", "vendor_id": "V1"},
            {"id": "I2", "category": "FURNITURE", "vendor_id": "V2"}
        ],
        "site_status": {"painting_done": True},
        "site_id": "S1"
    }
    result = orchestrator.orchestrate_collaboration("sess1", context)
    assert result["status"] == "SUCCESS"
    assert "collaboration_trace" in result
    assert result["site_readiness"]["is_ready"] is True
    # Should detect conflict because both items have same default scheduled time in mock engine
    assert len(result["conflicts"]) > 0
