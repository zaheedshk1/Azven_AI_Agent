from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import VendorCoordinationTrace, VendorCoordinationTraceType
import uuid

class ProcurementReasoningBridge:
    def generate_shared_reasoning(self, session_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates a shared reasoning layer for multi-agent procurement.
        """
        logic = ["Building shared procurement reasoning bridge."]
        
        # Cross-agent signals
        signals = {
            "CLIENT_LUXURY_EXPECTATION": context.get("luxury_score", 0.5),
            "INTERIOR_MOOD_ALIGNMENT": context.get("mood", "NEUTRAL"),
            "ARCHITECTURAL_SPATIAL_CONSTRAINT": context.get("spatial_constraints", []),
            "BOQ_BUDGET_PRESSURE": context.get("budget_status", "STABLE")
        }
        
        for k, v in signals.items():
            logic.append(f"Ingested signal: {k} = {v}")
            
        trace = VendorCoordinationTrace(
            id=f"REASON_{uuid.uuid4().hex[:6]}",
            type=VendorCoordinationTraceType.NEGOTIATION,
            session_id=session_id,
            description="Shared multi-agent procurement reasoning",
            involved_agents=["Client", "Interior", "Architectural", "BOQ", "Vendor"],
            logic_chain=logic
        )
        
        return {
            "shared_signals": signals,
            "reasoning_trace": trace
        }
