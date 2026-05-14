from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class BIMMemoryEngine(MemoryEngine):
    def store_bim_relationship(self, project_id: str, relationship_type: str, source: str, target: str):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.BIM,
            data={"relationship_type": relationship_type, "source": source, "target": target}
        )
