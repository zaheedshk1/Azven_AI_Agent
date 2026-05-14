from typing import List, Dict, Any
from .memory_engine import MemoryEngine
from ..models.memory_models import MemoryCategory, MemoryRecord

class ComplianceMemoryEngine(MemoryEngine):
    def store_compliance_outcome(self, project_id: str, rule_id: str, result: str, details: Dict[str, Any]):
        return self.store_record(
            project_id=project_id,
            category=MemoryCategory.COMPLIANCE,
            data={"rule_id": rule_id, "result": result, "details": details}
        )
