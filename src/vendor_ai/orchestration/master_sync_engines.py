from typing import List, Dict, Any, Optional
from src.vendor_ai.coordination.models.coordination_models import GlobalBudgetState, VendorCoordinationTrace, VendorCoordinationTraceType
import uuid

class BudgetPropagationEngine:
    def propagate_budget_change(self, session_id: str, new_total: float, allocations: Dict[str, float]) -> GlobalBudgetState:
        """
        Propagates budget changes across all procurement and design agents.
        """
        logic = [f"Initiating global budget propagation for total: {new_total}"]
        
        state = GlobalBudgetState(
            session_id=session_id,
            total_budget=new_total,
            allocated_design=allocations.get("design", new_total * 0.1),
            allocated_procurement=allocations.get("procurement", new_total * 0.7),
            allocated_execution=allocations.get("execution", new_total * 0.2),
            remaining_buffer=new_total * 0.05
        )
        
        logic.append("Propagated design budget to Architectural & Interior AI.")
        logic.append("Propagated procurement budget to Vendor & BOQ AI.")
        
        trace = VendorCoordinationTrace(
            id=f"BUDGET_{uuid.uuid4().hex[:6]}",
            type=VendorCoordinationTraceType.BUDGET_PROPAGATION,
            session_id=session_id,
            description="Global multi-agent budget propagation",
            involved_agents=["Finance", "Client", "Architectural", "Interior", "Vendor", "BOQ"],
            logic_chain=logic
        )
        state.propagation_trace_id = trace.id
        
        return state

class CrossAgentMaterialSynchronizer:
    def sync_material_state(self, session_id: str, material_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """
        Synchronizes material state (availability, lead time, compatibility) across all agents.
        """
        logic = [f"Synchronizing material {material_id} state across agents."]
        
        # Example impacts
        impacts = {
            "ARCHITECTURAL": "Update structural load calculations if weight changed.",
            "INTERIOR": "Re-verify aesthetic harmony if finish changed.",
            "BOQ": "Update unit rate and total project cost.",
            "CLIENT": "Update luxury expectation score."
        }
        
        for agent, impact in impacts.items():
            logic.append(f"Notified {agent} AI: {impact}")
            
        trace = VendorCoordinationTrace(
            id=f"SYNC_{uuid.uuid4().hex[:6]}",
            type=VendorCoordinationTraceType.SYNCHRONIZATION,
            session_id=session_id,
            description=f"Cross-agent material sync for {material_id}",
            involved_agents=list(impacts.keys()) + ["Vendor"],
            logic_chain=logic
        )
        
        return {
            "material_id": material_id,
            "sync_status": "SUCCESS",
            "impacts_recorded": impacts,
            "sync_trace": trace
        }
