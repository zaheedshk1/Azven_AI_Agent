from typing import List, Dict, Any
from .task_dependency_graph import TaskDependencyGraph

class WorkflowValidator:
    """
    Detects risky workflow chains and circular dependencies.
    """
    def __init__(self, graph: TaskDependencyGraph):
        self.graph = graph

    def validate(self) -> Dict[str, Any]:
        results = {
            "is_valid": True,
            "errors": [],
            "warnings": []
        }
        
        # 1. Check for circular dependencies
        if self.graph.has_circular_dependency():
            results["is_valid"] = False
            results["errors"].append("Circular dependency detected.")
            
        # 2. Check for missing dependency definitions
        for tid, deps in self.graph.dependencies.items():
            for dep in deps:
                if dep not in self.graph.tasks:
                    results["is_valid"] = False
                    results["errors"].append(f"Task '{tid}' depends on undefined task '{dep}'.")
                    
        return results
