from typing import Dict, List, Set
from ..models.planning_models import PlanningTask, TaskDependency

class TaskDependencyGraph:
    """
    Maintains and analyzes the dependency relationships between tasks.
    """
    def __init__(self):
        self.dependencies: Dict[str, List[str]] = {}
        self.tasks: Dict[str, PlanningTask] = {}

    def add_task(self, task: PlanningTask, depends_on: List[str] = None):
        self.tasks[task.task_id] = task
        self.dependencies[task.task_id] = depends_on or []

    def get_dependencies(self, task_id: str) -> List[str]:
        return self.dependencies.get(task_id, [])

    def has_circular_dependency(self) -> bool:
        visited = set()
        stack = set()

        def visit(node):
            if node in stack:
                return True
            if node in visited:
                return False
            
            stack.add(node)
            for neighbor in self.dependencies.get(node, []):
                if visit(neighbor):
                    return True
            stack.remove(node)
            visited.add(node)
            return False

        for task_id in self.tasks:
            if visit(task_id):
                return True
        return False

    def get_graph(self) -> Dict[str, List[str]]:
        return self.dependencies
