from typing import List, Dict
from ..models.planning_models import PlanningTask

class ExecutionPriorityEngine:
    """
    Manages task priorities based on safety and architectural criticality.
    """
    def __init__(self):
        self.priority_map = {
            "FIRE_SAFETY": 1,
            "STRUCTURE": 1,
            "EVACUATION": 1,
            "ACCESSIBILITY": 2,
            "MEP": 2,
            "COST": 3,
            "LAYOUT": 3,
            "GEOMETRY": 1, # Foundation for everything
            "SEMANTIC": 2
        }

    def get_priority(self, agent_type: str) -> int:
        return self.priority_map.get(agent_type.upper(), 4)

    def sort_by_priority(self, task_ids: List[str], tasks: Dict[str, PlanningTask]) -> List[str]:
        return sorted(task_ids, key=lambda tid: self.get_priority(tasks[tid].agent_type))
