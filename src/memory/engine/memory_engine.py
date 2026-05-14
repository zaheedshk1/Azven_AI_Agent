import uuid
from typing import List, Dict, Any, Optional
from ..models.memory_models import MemoryRecord, MemoryCategory, MemoryPriority
from ..storage.memory_store import MemoryStore

class MemoryEngine:
    """
    Base memory engine providing core storage and retrieval functionality.
    """
    def __init__(self, store: Optional[MemoryStore] = None):
        self.store = store or MemoryStore()

    def store_record(self, project_id: str, category: MemoryCategory, 
                     data: Dict[str, Any], priority: MemoryPriority = MemoryPriority.MEDIUM,
                     workflow_id: Optional[str] = None, metadata: Dict[str, Any] = {}) -> MemoryRecord:
        record = MemoryRecord(
            record_id=f"REC_{uuid.uuid4().hex[:8]}",
            category=category,
            priority=priority,
            project_id=project_id,
            workflow_id=workflow_id,
            data=data,
            metadata=metadata
        )
        self.store.save_record(record)
        return record

    def get_records(self, category: MemoryCategory) -> List[MemoryRecord]:
        raw_records = self.store.load_records(category)
        return [MemoryRecord(**r) for r in raw_records]
