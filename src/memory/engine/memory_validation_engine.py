from typing import List
from ..models.memory_models import MemoryIntegrityResult, MemoryCategory
from .memory_engine import MemoryEngine

class MemoryValidationEngine:
    """
    Ensures the integrity of all memory records.
    """
    def __init__(self, base_engine: MemoryEngine):
        self.base_engine = base_engine

    def validate_memory(self) -> MemoryIntegrityResult:
        errors = []
        orphan_nodes = []
        
        # 1. Check for broken references (e.g., workflow_id without corresponding workflow record)
        workflows = {r.workflow_id for r in self.base_engine.get_records(MemoryCategory.WORKFLOW)}
        
        for cat in MemoryCategory:
            if cat == MemoryCategory.WORKFLOW: continue
            records = self.base_engine.get_records(cat)
            for r in records:
                if r.workflow_id and r.workflow_id not in workflows:
                    errors.append(f"Broken workflow reference: {r.record_id} -> {r.workflow_id}")

        return MemoryIntegrityResult(
            is_valid=len(errors) == 0,
            errors=errors,
            orphan_nodes=orphan_nodes
        )
