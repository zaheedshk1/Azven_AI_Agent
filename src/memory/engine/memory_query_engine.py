from typing import List, Optional
from ..models.memory_models import MemoryRecord, MemoryCategory, MemoryPriority, MemoryQuery, MemoryResult
from .memory_engine import MemoryEngine

class MemoryQueryEngine:
    """
    Deterministic querying engine for memory records.
    """
    def __init__(self, base_engine: MemoryEngine):
        self.base_engine = base_engine

    def query(self, request: MemoryQuery) -> MemoryResult:
        all_categories = list(MemoryCategory) if not request.category else [request.category]
        results = []
        
        for cat in all_categories:
            records = self.base_engine.get_records(cat)
            
            for r in records:
                if request.project_id and r.project_id != request.project_id:
                    continue
                if request.priority and r.priority != request.priority:
                    continue
                if request.start_time and r.timestamp < request.start_time:
                    continue
                if request.end_time and r.timestamp > request.end_time:
                    continue
                
                # Keyword search (simple deterministic)
                if request.keywords:
                    found = False
                    data_str = str(r.data).lower()
                    for k in request.keywords:
                        if k.lower() in data_str:
                            found = True
                            break
                    if not found:
                        continue
                        
                results.append(r)
        
        return MemoryResult(
            records=results,
            total_found=len(results)
        )
