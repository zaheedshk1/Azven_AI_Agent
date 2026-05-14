from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class WorkflowMemoryEngine(MemoryEngine):
    def store_workflow_event(self, project_id: str, workflow_id: str, event: str, details: Dict[str, Any]):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.WORKFLOW,
            workflow_id=workflow_id,
            data={"event": event, "details": details}
        )

    def get_workflow_history(self, workflow_id: str) -> List[MemoryRecord]:
        all_records = self.get_records(MemoryCategory.WORKFLOW)
        return [r for r in all_records if r.workflow_id == workflow_id]
