from typing import List, Dict, Any
from src.vendor_ai.coordination.synchronization_engine import ProcurementSynchronizationEngine
from src.vendor_ai.coordination.cross_agent_material_engine import CrossAgentMaterialEngine
from src.vendor_ai.coordination.vendor_optimization_engine import VendorOptimizationEngine
from src.vendor_ai.coordination.procurement_decision_engine import ProcurementDecisionEngine
from src.vendor_ai.coordination.vendor_compliance_bridge import VendorComplianceBridge
from src.vendor_ai.coordination.procurement_reasoning_bridge import ProcurementReasoningBridge
from src.vendor_ai.coordination.models.coordination_models import VendorCoordinationTrace, VendorCoordinationTraceType
import uuid

class VendorCoordinationOrchestrator:
    def __init__(self):
        self.sync_engine = ProcurementSynchronizationEngine()
        self.material_engine = CrossAgentMaterialEngine()
        self.opt_engine = VendorOptimizationEngine()
        self.decision_engine = ProcurementDecisionEngine()
        self.compliance_bridge = VendorComplianceBridge()
        self.reasoning_bridge = ProcurementReasoningBridge()

    def orchestrate_coordination(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Orchestrates full vendor multi-agent coordination.
        """
        items = context.get("items", [])
        logic = ["Starting Vendor Multi-Agent Coordination Orchestration."]
        
        # 1. Synchronization
        sync_result = self.sync_engine.synchronize_procurement_state(session_id, items)
        logic.append("Synchronized procurement state across ecosystem.")
        
        # 2. Shared Reasoning
        reasoning = self.reasoning_bridge.generate_shared_reasoning(session_id, context)
        logic.append("Generated shared multi-agent reasoning bridge.")
        
        # 3. Compliance & Consensus
        consensus_reports = []
        for item in items:
            # Mock agent feedback for decision engine
            feedback = {
                "Architectural": {"score": 0.8},
                "Interior": {"score": 0.9},
                "Compliance": {"score": 0.7},
                "BOQ": {"score": 0.85}
            }
            consensus = self.decision_engine.generate_consensus(item["id"], feedback)
            consensus_reports.append(consensus.model_dump())
            
        logic.append(f"Generated consensus for {len(items)} items.")
        
        # 4. Optimization
        opt_result = self.opt_engine.optimize_procurement(session_id, items)
        logic.append("Identified procurement optimizations.")
        
        # 5. Final Coordination Trace
        trace = VendorCoordinationTrace(
            id=f"ORCH_{uuid.uuid4().hex[:6]}",
            type=VendorCoordinationTraceType.ORCHESTRATION,
            session_id=session_id,
            description="Master multi-agent vendor coordination",
            involved_agents=["Vendor", "Architectural", "Interior", "BOQ", "Compliance", "Client"],
            logic_chain=logic
        )
        
        return {
            "session_id": session_id,
            "sync": sync_result,
            "reasoning": reasoning,
            "consensus": consensus_reports,
            "optimizations": opt_result,
            "orchestration_trace": trace,
            "status": "SUCCESS"
        }
