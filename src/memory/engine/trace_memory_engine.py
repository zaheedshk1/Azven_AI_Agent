from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class TraceMemoryEngine(MemoryEngine):
    def store_trace(self, project_id: str, trace_type: str, steps: List[Dict[str, Any]]):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.TRACE,
            data={"trace_type": trace_type, "steps": steps}
        )
