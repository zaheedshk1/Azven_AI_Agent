from typing import List, Dict, Any, Optional
from src.vendor_ai.orchestration.master_sync_engines import BudgetPropagationEngine, CrossAgentMaterialSynchronizer
from src.vendor_ai.orchestration.negotiation_engines import VendorAwareOptimizationEngine, ProcurementConflictResolver
from src.vendor_ai.coordination.procurement_reasoning_bridge import ProcurementReasoningBridge
from src.vendor_ai.coordination.procurement_decision_engine import ProcurementDecisionEngine
from src.vendor_ai.coordination.models.coordination_models import VendorCoordinationTrace, VendorCoordinationTraceType, VendorAgentConflict
import uuid

class VendorMultiAgentCoordinator:
    def __init__(self):
        self.budget_engine = BudgetPropagationEngine()
        self.material_sync = CrossAgentMaterialSynchronizer()
        self.opt_engine = VendorAwareOptimizationEngine()
        self.conflict_resolver = ProcurementConflictResolver()
        self.reasoning_bridge = ProcurementReasoningBridge()
        self.decision_engine = ProcurementDecisionEngine()

    def orchestrate_master_coordination(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Master orchestration for full multi-agent procurement and execution.
        """
        logic = ["Initiating Master Multi-Agent Coordination cycle."]
        items = context.get("items", [])
        
        # 1. Global Budget Propagation
        budget_state = self.budget_engine.propagate_budget_change(
            session_id, 
            context.get("total_budget", 1000000), 
            context.get("allocations", {})
        )
        logic.append(f"Propagated global budget. Trace: {budget_state.propagation_trace_id}")
        
        # 2. Shared Reasoning
        reasoning = self.reasoning_bridge.generate_shared_reasoning(session_id, context)
        logic.append("Synchronized shared multi-agent reasoning.")
        
        # 3. Vendor-Aware Optimization
        optimizations = self.opt_engine.optimize_design(session_id, context)
        logic.append(f"Identified {len(optimizations.get('optimizations', []))} design optimizations.")
        
        # 4. Conflict Resolution (Simulation)
        mock_conflicts = [
            VendorAgentConflict(
                id=f"CONF_{uuid.uuid4().hex[:4]}",
                agents=["Interior", "Vendor"],
                conflict_type="LEAD_TIME",
                description="Imported veneer delayed by 20 days",
                severity="HIGH",
                resolution_proposal="Switch to local alternative"
            )
        ]
        resolutions = self.conflict_resolver.resolve_conflicts(session_id, mock_conflicts)
        logic.append(f"Resolved {len(resolutions)} multi-agent conflicts.")
        
        # 5. Multi-Agent Consensus
        consensus_reports = []
        for item in items:
            feedback = {"Architectural": {"score": 0.8}, "Interior": {"score": 0.9}, "Compliance": {"score": 0.8}}
            consensus = self.decision_engine.generate_consensus(item["id"], feedback)
            consensus_reports.append(consensus.model_dump())
        logic.append(f"Generated consensus for {len(items)} items.")
        
        # 6. Master Trace
        trace = VendorCoordinationTrace(
            id=f"MASTER_ORCH_{uuid.uuid4().hex[:6]}",
            type=VendorCoordinationTraceType.ORCHESTRATION,
            session_id=session_id,
            description="Master multi-agent coordination (Phase 26.10)",
            involved_agents=["Architectural", "Interior", "Client", "BOQ", "Compliance", "Vendor", "Finance"],
            logic_chain=logic
        )
        
        return {
            "session_id": session_id,
            "budget_state": budget_state.model_dump(),
            "reasoning": reasoning,
            "optimizations": optimizations,
            "resolutions": resolutions,
            "consensus": consensus_reports,
            "master_trace": trace.model_dump(),
            "status": "SUCCESS"
        }
