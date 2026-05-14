from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import VendorCoordinationTrace, VendorCoordinationTraceType, VendorAgentConflict
import uuid

class VendorAwareOptimizationEngine:
    def optimize_design(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Optimizes design based on procurement realities (availability, cost, lead time).
        """
        logic = ["Evaluating vendor-aware design optimizations."]
        optimizations = []
        
        # Example optimization: Substitution for speed
        if context.get("timeline_pressure") == "HIGH":
            optimizations.append({
                "type": "MATERIAL_SUBSTITUTION",
                "reason": "Reduce lead time by 15 days",
                "recommendation": "Use local premium laminate instead of imported veneer."
            })
            logic.append("High timeline pressure detected. Recommending local premium alternatives.")
            
        trace = VendorCoordinationTrace(
            id=f"OPT_{uuid.uuid4().hex[:6]}",
            type=VendorCoordinationTraceType.OPTIMIZATION,
            session_id=session_id,
            description="Vendor-aware design optimization",
            involved_agents=["Vendor", "Architectural", "Interior"],
            logic_chain=logic
        )
        
        return {
            "optimizations": optimizations,
            "optimization_trace": trace
        }

class ProcurementConflictResolver:
    def resolve_conflicts(self, session_id: str, active_conflicts: List[VendorAgentConflict]) -> List[Dict[str, Any]]:
        """
        Mediates and resolves conflicts between design and procurement agents.
        """
        resolutions = []
        for conflict in active_conflicts:
            resolution = {
                "conflict_id": conflict.id,
                "status": "RESOLVED",
                "proposal": conflict.resolution_proposal,
                "negotiation_trace": f"Mediated between {', '.join(conflict.agents)}."
            }
            
            if conflict.conflict_type == "BUDGET":
                resolution["proposal"] = "Seek cost-optimized substitution with similar aesthetic."
            elif conflict.conflict_type == "LEAD_TIME":
                resolution["proposal"] = "Re-sequence installation to allow later delivery."
                
            resolutions.append(resolution)
            
        return resolutions
