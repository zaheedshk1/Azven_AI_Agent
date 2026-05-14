from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class ReasoningMemoryEngine(MemoryEngine):
    def store_reasoning_trace(self, project_id: str, reasoning_type: str, steps: List[Dict[str, Any]], conclusion: str):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.REASONING,
            data={"reasoning_type": reasoning_type, "steps": steps, "conclusion": conclusion}
        )
