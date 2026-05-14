import uuid
import json
from typing import Dict, Any
from ..models.memory_models import MemorySnapshot, MemoryCategory
from .memory_engine import MemoryEngine

class MemorySnapshotEngine:
    """
    Captures full project intelligence states as snapshots.
    """
    def __init__(self, base_engine: MemoryEngine):
        self.base_engine = base_engine

    def create_snapshot(self, project_id: str) -> MemorySnapshot:
        # Aggregate latest state from all categories
        full_state = {}
        for cat in MemoryCategory:
            records = self.base_engine.get_records(cat)
            project_records = [r.model_dump() for r in records if r.project_id == project_id]
            full_state[cat.value] = project_records

        snapshot = MemorySnapshot(
            snapshot_id=f"SNAP_{uuid.uuid4().hex[:8]}",
            project_id=project_id,
            state=full_state
        )
        
        # We can store snapshots in a separate file or as a PROJECT category record
        self.base_engine.store_record(
            project_id=project_id,
            category=MemoryCategory.PROJECT,
            data={"snapshot_id": snapshot.snapshot_id, "snapshot": snapshot.model_dump()},
            metadata={"is_snapshot": True}
        )
        
        return snapshot
