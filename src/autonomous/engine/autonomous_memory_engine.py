from typing import Dict, Any
from src.memory.engine.memory_orchestrator import MemoryOrchestrator
from src.memory.models.memory_models import MemoryCategory

class AutonomousMemoryEngine:
    """
    Integrates long-term memory persistence for all autonomous design events.
    """
    def __init__(self):
        self.orchestrator = MemoryOrchestrator()

    def store_decision(self, project_id: str, decision: Dict[str, Any]):
        return self.orchestrator.store(
            project_id=project_id,
            category=MemoryCategory.REASONING,
            data=decision,
            priority="HIGH"
        )

    def store_result(self, project_id: str, result: Dict[str, Any]):
        return self.orchestrator.store(
            project_id=project_id,
            category=MemoryCategory.PROJECT,
            data=result,
            priority="CRITICAL"
        )
