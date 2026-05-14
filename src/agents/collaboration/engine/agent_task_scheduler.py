from typing import List, Dict, Any
from .agent_dependency_engine import AgentDependencyEngine
from .agent_priority_engine import AgentPriorityEngine
from ..models.collaboration_models import AgentTask

class AgentTaskScheduler:
    """
    Schedules and sequences agent tasks based on dependencies and priorities.
    """
    def __init__(self, dependency_engine: AgentDependencyEngine, priority_engine: AgentPriorityEngine):
        self.dependency_engine = dependency_engine
        self.priority_engine = priority_engine

    def schedule_tasks(self, tasks: List[AgentTask]) -> List[AgentTask]:
        """
        Orders tasks such that dependencies are met and priorities are respected.
        """
        agent_ids = [t.target_agent for t in tasks]
        execution_order = self.dependency_engine.resolve_execution_order(agent_ids)
        
        # Map tasks to agent IDs
        task_map = {t.target_agent: t for t in tasks}
        
        scheduled_tasks = []
        for agent_id in execution_order:
            if agent_id in task_map:
                scheduled_tasks.append(task_map[agent_id])
                
        return scheduled_tasks
