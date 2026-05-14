import uuid
from typing import List, Dict
from .task_dependency_graph import TaskDependencyGraph
from .parallel_execution_engine import ParallelExecutionEngine
from .execution_priority_engine import ExecutionPriorityEngine
from ..models.planning_models import WorkflowPlan, ExecutionStep

class WorkflowScheduler:
    """
    Optimizes and generates a scheduled workflow plan.
    """
    def __init__(self, graph: TaskDependencyGraph, 
                 parallel_engine: ParallelExecutionEngine,
                 priority_engine: ExecutionPriorityEngine):
        self.graph = graph
        self.parallel_engine = parallel_engine
        self.priority_engine = priority_engine

    def schedule_workflow(self) -> WorkflowPlan:
        # 1. Group tasks that can run in parallel
        parallel_groups = self.parallel_engine.group_parallel_tasks()
        
        # 2. Within each parallel group, sort by priority for clarity
        steps = []
        for i, group in enumerate(parallel_groups):
            sorted_tasks = self.priority_engine.sort_by_priority(group, self.graph.tasks)
            steps.append(ExecutionStep(
                step_number=i + 1,
                tasks=sorted_tasks
            ))
            
        return WorkflowPlan(
            plan_id=str(uuid.uuid4()),
            steps=steps,
            total_steps=len(steps)
        )
