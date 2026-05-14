from typing import List, Dict, Any, Optional
from .memory_engine import MemoryEngine
from .project_memory_engine import ProjectMemoryEngine
from .workflow_memory_engine import WorkflowMemoryEngine
from .compliance_memory_engine import ComplianceMemoryEngine
from .bim_memory_engine import BIMMemoryEngine
from .reasoning_memory_engine import ReasoningMemoryEngine
from .optimization_memory_engine import OptimizationMemoryEngine
from .correction_memory_engine import CorrectionMemoryEngine
from .collaboration_memory_engine import CollaborationMemoryEngine
from .trace_memory_engine import TraceMemoryEngine
from .memory_query_engine import MemoryQueryEngine
from .memory_snapshot_engine import MemorySnapshotEngine
from .memory_validation_engine import MemoryValidationEngine
from ..models.memory_models import MemoryRecord, MemoryCategory, MemoryQuery, MemoryResult, MemorySnapshot

class MemoryOrchestrator:
    """
    Main orchestrator for the Long-Term Memory System.
    """
    def __init__(self):
        self.base_engine = MemoryEngine()
        self.project_engine = ProjectMemoryEngine(self.base_engine.store)
        self.workflow_engine = WorkflowMemoryEngine(self.base_engine.store)
        self.compliance_engine = ComplianceMemoryEngine(self.base_engine.store)
        self.bim_engine = BIMMemoryEngine(self.base_engine.store)
        self.reasoning_engine = ReasoningMemoryEngine(self.base_engine.store)
        self.optimization_engine = OptimizationMemoryEngine(self.base_engine.store)
        self.correction_engine = CorrectionMemoryEngine(self.base_engine.store)
        self.collaboration_engine = CollaborationMemoryEngine(self.base_engine.store)
        self.trace_engine = TraceMemoryEngine(self.base_engine.store)
        
        self.query_engine = MemoryQueryEngine(self.base_engine)
        self.snapshot_engine = MemorySnapshotEngine(self.base_engine)
        self.validation_engine = MemoryValidationEngine(self.base_engine)

    def store(self, project_id: str, category: MemoryCategory, data: Dict[str, Any], **kwargs) -> MemoryRecord:
        return self.base_engine.store_record(project_id, category, data, **kwargs)

    def query(self, request: MemoryQuery) -> MemoryResult:
        return self.query_engine.query(request)

    def create_snapshot(self, project_id: str) -> MemorySnapshot:
        return self.snapshot_engine.create_snapshot(project_id)

    def validate(self):
        return self.validation_engine.validate_memory()

    def get_status(self) -> Dict[str, Any]:
        status = {
            "status": "Long-Term Memory System Active",
            "categories": [c.value for c in MemoryCategory],
            "record_counts": {}
        }
        for cat in MemoryCategory:
            status["record_counts"][cat.value] = len(self.base_engine.get_records(cat))
        return status
