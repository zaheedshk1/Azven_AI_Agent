from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from enum import Enum

class MemoryCategory(str, Enum):
    PROJECT = "PROJECT"
    WORKFLOW = "WORKFLOW"
    REASONING = "REASONING"
    COMPLIANCE = "COMPLIANCE"
    BIM = "BIM"
    OPTIMIZATION = "OPTIMIZATION"
    CORRECTION = "CORRECTION"
    COLLABORATION = "COLLABORATION"
    TRACE = "TRACE"

class MemoryPriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class MemoryRecord(BaseModel):
    record_id: str
    category: MemoryCategory
    priority: MemoryPriority
    project_id: str
    workflow_id: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    data: Dict[str, Any]
    metadata: Dict[str, Any] = {}

class ProjectMemory(BaseModel):
    project_id: str
    history: List[MemoryRecord]
    snapshots: List[str] = [] # List of Snapshot IDs

class WorkflowMemory(BaseModel):
    workflow_id: str
    events: List[MemoryRecord]
    status: str

class ReasoningMemory(BaseModel):
    reasoning_id: str
    steps: List[Dict[str, Any]]
    conclusion: str

class ComplianceMemory(BaseModel):
    audit_id: str
    outcomes: List[Dict[str, Any]]
    violations: List[str]

class BIMMemory(BaseModel):
    snapshot_id: str
    semantic_relationships: List[Dict[str, str]]

class OptimizationMemory(BaseModel):
    optimization_id: str
    decisions: List[Dict[str, Any]]

class CollaborationMemory(BaseModel):
    collaboration_id: str
    messages: List[Dict[str, Any]]

class RecoveryMemory(BaseModel):
    recovery_id: str
    failure_trace: Dict[str, Any]
    correction_steps: List[str]

class TraceMemory(BaseModel):
    trace_id: str
    steps: List[Dict[str, Any]]

class MemorySnapshot(BaseModel):
    snapshot_id: str
    project_id: str
    timestamp: datetime = Field(default_factory=datetime.now)
    state: Dict[str, Any] # Full state capture

class MemoryQuery(BaseModel):
    project_id: Optional[str] = None
    category: Optional[MemoryCategory] = None
    priority: Optional[MemoryPriority] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    keywords: List[str] = []

class MemoryResult(BaseModel):
    records: List[MemoryRecord]
    total_found: int

class MemoryRetentionPolicy(BaseModel):
    category: MemoryCategory
    retention_days: int

class MemoryIntegrityResult(BaseModel):
    is_valid: bool
    errors: List[str]
    orphan_nodes: List[str]
