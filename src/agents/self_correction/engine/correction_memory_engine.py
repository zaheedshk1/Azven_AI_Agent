from typing import Dict, List
from ..models.correction_models import FailureEvent, RecoveryWorkflow

class CorrectionMemoryEngine:
    """
    Persists failure history and correction attempts.
    """
    def __init__(self):
        self.failure_history: List[FailureEvent] = []
        self.recovery_history: List[RecoveryWorkflow] = []

    def store_failure(self, failure: FailureEvent):
        self.failure_history.append(failure)

    def store_recovery(self, recovery: RecoveryWorkflow):
        self.recovery_history.append(recovery)

    def get_failures_by_component(self, component: str) -> List[FailureEvent]:
        return [f for f in self.failure_history if f.source_component == component]
