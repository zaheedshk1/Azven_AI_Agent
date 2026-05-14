from typing import Dict, Any, List, Optional
from .workflow_recovery_engine import WorkflowRecoveryEngine
from .failure_detector import FailureDetector
from .escalation_engine import EscalationEngine
from ..models.correction_models import FailureEvent, CorrectionResult, RecoveryState

class CorrectionOrchestrator:
    """
    Main orchestrator for the Self-Correction Engine.
    """
    def __init__(self):
        self.recovery_engine = WorkflowRecoveryEngine()
        self.detector = FailureDetector()
        self.escalation_engine = EscalationEngine()
        self.history: List[Dict[str, Any]] = []

    def analyze_and_correct(self, component: str, result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Detects failures in a result and attempts deterministic correction.
        """
        failure = self.detector.detect_failure(component, result)
        if not failure:
            return {"status": "NO_FAILURE_DETECTED", "original_result": result}

        # Failure detected, initiate recovery
        recovery_workflow = self.recovery_engine.initiate_recovery(failure)
        recovery_result = self.recovery_engine.execute_recovery(recovery_workflow.recovery_id)
        
        # Log to history
        self.history.append({
            "failure": failure.model_dump(),
            "recovery": recovery_result.model_dump()
        })

        return {
            "status": "CORRECTION_ATTEMPTED",
            "failure": failure.model_dump(),
            "recovery_result": recovery_result.model_dump()
        }

    def escalate_failure(self, failure_id: str) -> Dict[str, Any]:
        # Find failure in history or active recoveries
        # For now, we simulate finding the failure
        mock_failure = FailureEvent(
            failure_id=failure_id,
            failure_type="AGENT_CRASH",
            severity="HIGH",
            description="Persistent agent failure",
            source_component="Unknown"
        )
        decision = self.escalation_engine.escalate(mock_failure)
        return decision.model_dump()

    def get_status(self) -> Dict[str, Any]:
        return {
            "status": "Self-Correction Engine Active",
            "capabilities": [
                "Failure Detection",
                "Root Cause Analysis",
                "Deterministic Correction Planning",
                "Retry & Rollback",
                "Escalation Logic"
            ],
            "history_count": len(self.history)
        }
