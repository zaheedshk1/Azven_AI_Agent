from typing import List, Dict, Set
from .task_dependency_graph import TaskDependencyGraph

class ParallelExecutionEngine:
    """
    Identifies tasks that can be executed in parallel.
    """
    def __init__(self, graph: TaskDependencyGraph):
        self.graph = graph

    def group_parallel_tasks(self) -> List[List[str]]:
        """
        Groups tasks into execution steps where tasks in each step can run in parallel.
        """
        if self.graph.has_circular_dependency():
            raise ValueError("Circular dependency detected.")

        # Copy graph for processing
        remaining_tasks = set(self.graph.tasks.keys())
        dependencies = {tid: set(deps) for tid, deps in self.graph.dependencies.items()}
        
        steps = []
        while remaining_tasks:
            # Tasks with no remaining dependencies
            ready_tasks = [tid for tid in remaining_tasks if not (dependencies[tid] & remaining_tasks)]
            
            if not ready_tasks:
                # This shouldn't happen if there are no circular dependencies
                break
                
            steps.append(ready_tasks)
            remaining_tasks -= set(ready_tasks)
            
        return steps
