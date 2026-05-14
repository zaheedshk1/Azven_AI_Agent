from typing import List, Dict, Set
from .task_dependency_graph import TaskDependencyGraph

class DependencyResolver:
    """
    Resolves execution order based on task dependencies.
    """
    def __init__(self, graph: TaskDependencyGraph):
        self.graph = graph

    def resolve_execution_order(self) -> List[str]:
        """
        Performs a topological sort to determine the linear execution order.
        """
        if self.graph.has_circular_dependency():
            raise ValueError("Circular dependency detected in task graph.")

        ordered = []
        visited = set()

        def visit(node):
            if node not in visited:
                visited.add(node)
                for neighbor in self.graph.get_dependencies(node):
                    visit(neighbor)
                ordered.append(node)

        for task_id in self.graph.tasks:
            visit(task_id)

        return ordered
