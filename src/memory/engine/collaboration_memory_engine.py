from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class CollaborationMemoryEngine(MemoryEngine):
    def store_collaboration_event(self, project_id: str, agents: List[str], task: str, outcome: str):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.COLLABORATION,
            data={"agents": agents, "task": task, "outcome": outcome}
        )
