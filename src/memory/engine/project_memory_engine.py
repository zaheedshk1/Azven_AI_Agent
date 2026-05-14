from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class ProjectMemoryEngine(MemoryEngine):
    def store_project_event(self, project_id: str, event_type: str, details: Dict[str, Any]):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.PROJECT,
            data={"event_type": event_type, "details": details}
        )

    def get_project_history(self, project_id: str) -> List[MemoryRecord]:
        all_records = self.get_records(MemoryCategory.PROJECT)
        return [r for r in all_records if r.project_id == project_id]
