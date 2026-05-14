import pytest
from src.vendor_ai.orchestration.vendor_coordination_orchestrator import VendorCoordinationOrchestrator
from src.vendor_ai.coordination.synchronization_engine import ProcurementSynchronizationEngine
from src.vendor_ai.coordination.vendor_optimization_engine import VendorOptimizationEngine
from src.vendor_ai.coordination.procurement_decision_engine import ProcurementDecisionEngine
from src.vendor_ai.coordination.cross_agent_material_engine import CrossAgentMaterialEngine

def test_procurement_synchronization():
    engine = ProcurementSynchronizationEngine()
    items = [{"id": "P1", "vendor_id": "V1"}]
    result = engine.synchronize_procurement_state("session_123", items)
    assert result["status"] == "SUCCESS"
    assert result["sync_trace"].involved_agents == ["Architectural", "Interior", "BOQ", "Compliance"]

def test_cross_agent_material_approval():
    engine = CrossAgentMaterialEngine()
    # Scenario: Partial approval
    engine.update_material_approval("MAT1", "Architectural", True)
    engine.update_material_approval("MAT1", "Interior", True)
    state = engine.update_material_approval("MAT1", "Compliance", False)
    assert state.current_status == "IN_REVIEW"
    assert engine.get_material_readiness("MAT1") is False
    
    # Scenario: Full approval
    engine.update_material_approval("MAT1", "Compliance", True)
    assert engine.get_material_readiness("MAT1") is True

def test_procurement_consensus():
    engine = ProcurementDecisionEngine()
    feedback = {
        "Architectural": {"score": 0.8},
        "Interior": {"score": 0.9},
        "Compliance": {"score": 0.4, "reason": "Minor fire safety concern"}
    }
    consensus = engine.generate_consensus("ITEM1", feedback)
    assert consensus.is_approved is False # Because one agent score is < 0.5
    assert consensus.recommendation == "SEEK_SUBSTITUTION"
    assert "Compliance raised concerns" in consensus.conflicts[0]

def test_vendor_optimization():
    engine = VendorOptimizationEngine()
    items = [
        {"id": "I1", "vendor_id": "V1"},
        {"id": "I2", "vendor_id": "V1"},
        {"id": "I3", "vendor_id": "V1"}
    ]
    result = engine.optimize_procurement("session_123", items)
    assert len(result["optimizations"]) == 1
    assert result["optimizations"][0]["type"] == "BATCH_ORDER"

def test_full_orchestration():
    orchestrator = VendorCoordinationOrchestrator()
    context = {
        "items": [{"id": "I1", "vendor_id": "V1"}],
        "luxury_score": 0.9,
        "mood": "LUXURY"
    }
    result = orchestrator.orchestrate_coordination("session_123", context)
    assert result["status"] == "SUCCESS"
    assert "sync" in result
    assert "reasoning" in result
    assert "consensus" in result
    assert result["orchestration_trace"] is not None
