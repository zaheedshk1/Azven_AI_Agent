import uuid
from ..models.correction_models import FailureEvent, FailureSeverity, EscalationDecision

class EscalationEngine:
    """
    Escalates unrecoverable failures for manual review.
    """
    def escalate(self, failure: FailureEvent) -> EscalationDecision:
        recommendation = "Manual architectural review required due to persistent failure."
        
        if failure.severity == FailureSeverity.CRITICAL:
            recommendation = "IMMEDIATE ARCHITECTURAL INTERVENTION REQUIRED: Critical system instability detected."
        elif failure.severity == FailureSeverity.HIGH:
            recommendation = "Senior Architect review requested: Multi-domain dependency mismatch detected."
            
        return EscalationDecision(
            decision_id=f"ESC_{uuid.uuid4().hex[:8]}",
            severity=failure.severity,
            recommendation=recommendation
        )
