from typing import List, Dict, Any
import uuid
from datetime import datetime
from src.vendor_ai.models.vendor_models import ProcurementTrace

class PricingTraceEngine:
    def generate_trace(self, action: str, subject_id: str, logic: List[str], impact: Dict[str, Any], confidence: float = 0.95) -> ProcurementTrace:
        """
        Generates an explainable trace for pricing decisions.
        """
        # We can add impact to metadata or just keep logic_chain
        extended_logic = logic + [f"IMPACT: {k}={v}" for k, v in impact.items()]
        
        return ProcurementTrace(
            id=f"PRICE_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            subject_id=subject_id,
            logic_chain=extended_logic,
            confidence=confidence,
            timestamp=datetime.now().isoformat()
        )
