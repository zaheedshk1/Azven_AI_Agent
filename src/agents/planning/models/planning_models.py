from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class PlanningTask(BaseModel):
    task_id: str
    agent_type: str
    description: str
    input_keys: List[str] = []
    output_keys: List[str] = []

class TaskDependency(BaseModel):
    task_id: str
    depends_on: List[str]

class ExecutionNode(BaseModel):
    task: PlanningTask
    dependencies: List[str]
    priority: int = 1

class ExecutionStep(BaseModel):
    step_number: int
    tasks: List[str]  # Task IDs to be executed in this step (can be parallel)

class ParallelExecutionGroup(BaseModel):
    group_id: str
    tasks: List[str]

class WorkflowPlan(BaseModel):
    plan_id: str
    steps: List[ExecutionStep]
    total_steps: int
    created_at: datetime = Field(default_factory=datetime.now)

class PlanningConstraint(BaseModel):
    constraint_id: str
    task_id: str
    blocking_condition: str

class PlanningPriority(BaseModel):
    category: str
    level: int  # 1: CRITICAL, 2: HIGH, 3: MEDIUM, 4: LOW

class WorkflowState(BaseModel):
    workflow_id: str
    status: str = "PENDING"
    current_step: int = 0
    completed_tasks: List[str] = []
    failed_tasks: List[str] = []

class PlanningDecision(BaseModel):
    decision_id: str
    reasoning: str
    outcome: str

class ExecutionRisk(BaseModel):
    risk_id: str
    severity: str
    description: str
    mitigation: str

class PlanningTrace(BaseModel):
    trace_id: str
    plan_id: str
    decisions: List[PlanningDecision]
    risks_detected: List[ExecutionRisk]
    execution_order: List[str]
    dependency_graph: Dict[str, List[str]]
