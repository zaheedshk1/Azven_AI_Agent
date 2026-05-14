from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class OptimizationMemoryEngine(MemoryEngine):
    def store_optimization_decision(self, project_id: str, component: str, improvement: str, reasoning: str):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.OPTIMIZATION,
            data={"component": component, "improvement": improvement, "reasoning": reasoning}
        )
