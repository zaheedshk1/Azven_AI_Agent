import pytest
from src.vendor_ai.orchestration.vendor_multi_agent_coordinator import VendorMultiAgentCoordinator
from src.vendor_ai.orchestration.master_sync_engines import BudgetPropagationEngine, CrossAgentMaterialSynchronizer
from src.vendor_ai.orchestration.negotiation_engines import VendorAwareOptimizationEngine, ProcurementConflictResolver

def test_budget_propagation():
    engine = BudgetPropagationEngine()
    allocations = {"design": 100000, "procurement": 800000, "execution": 100000}
    state = engine.propagate_budget_change("sess1", 1000000, allocations)
    assert state.total_budget == 1000000
    assert state.allocated_design == 100000
    assert state.propagation_trace_id is not None

def test_material_synchronization():
    engine = CrossAgentMaterialSynchronizer()
    result = engine.sync_material_state("sess1", "MAT_MARBLE", {"availability": "DELAYED"})
    assert result["sync_status"] == "SUCCESS"
    assert "ARCHITECTURAL" in result["impacts_recorded"]
    assert result["sync_trace"].involved_agents == ["ARCHITECTURAL", "INTERIOR", "BOQ", "CLIENT", "Vendor"]

def test_vendor_aware_optimization():
    engine = VendorAwareOptimizationEngine()
    context = {"timeline_pressure": "HIGH"}
    result = engine.optimize_design("sess1", context)
    assert len(result["optimizations"]) == 1
    assert result["optimizations"][0]["type"] == "MATERIAL_SUBSTITUTION"

def test_procurement_conflict_resolution():
    engine = ProcurementConflictResolver()
    from src.vendor_ai.coordination.models.coordination_models import VendorAgentConflict
    conflict = VendorAgentConflict(
        id="C1",
        agents=["Architectural", "Vendor"],
        conflict_type="LEAD_TIME",
        description="Material delay",
        severity="HIGH",
        resolution_proposal="TBD"
    )
    resolutions = engine.resolve_conflicts("sess1", [conflict])
    assert resolutions[0]["status"] == "RESOLVED"
    assert "Re-sequence" in resolutions[0]["proposal"]

def test_master_orchestration():
    coordinator = VendorMultiAgentCoordinator()
    context = {
        "items": [{"id": "ITEM1", "category": "LIGHTING"}],
        "total_budget": 500000,
        "timeline_pressure": "LOW"
    }
    result = coordinator.orchestrate_master_coordination("sess_master", context)
    assert result["status"] == "SUCCESS"
    assert "budget_state" in result
    assert "master_trace" in result
    assert len(result["consensus"]) == 1
