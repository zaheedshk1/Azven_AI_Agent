from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class AgentTask(BaseModel):
    task_id: str
    target_agent: str
    action: str
    payload: Dict[str, Any]
    priority: int = 1
    dependency_ids: List[str] = []
    status: str = "PENDING"

class AgentResponse(BaseModel):
    task_id: str
    agent_id: str
    status: str
    data: Any
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)

class AgentMessage(BaseModel):
    source_agent: str
    target_agent: str
    message_type: str
    payload: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.now)

class AgentMemory(BaseModel):
    key: str
    value: Any
    source_agent: str
    timestamp: datetime = Field(default_factory=datetime.now)

class AgentDependency(BaseModel):
    agent_id: str
    depends_on: List[str]

class AgentPriority(BaseModel):
    agent_id: str
    priority_level: int

class AgentWorkflow(BaseModel):
    workflow_id: str
    tasks: List[AgentTask]
    status: str = "IN_PROGRESS"

class AgentConflict(BaseModel):
    conflict_id: str
    involved_agents: List[str]
    description: str
    resolution: Optional[str] = None

class AgentExecutionTrace(BaseModel):
    trace_id: str
    steps: List[Dict[str, Any]]
    agents_involved: List[str]
    messages_exchanged: List[AgentMessage]
    final_result: Optional[Any] = None

class CollaborationSession(BaseModel):
    session_id: str
    start_time: datetime = Field(default_factory=datetime.now)
    memory: Dict[str, Any] = {}
    active_tasks: List[str] = []

class CollaborativeInsight(BaseModel):
    insight_type: str
    contributing_agents: List[str]
    conclusion: str
    recommendation: str
    evidence: Dict[str, Any]
