from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class CorrectionMemoryEngine(MemoryEngine):
    def store_correction_event(self, project_id: str, failure_type: str, action: str, result: str):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.CORRECTION,
            data={"failure_type": failure_type, "action": action, "result": result}
        )
