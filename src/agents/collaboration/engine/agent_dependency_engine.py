from typing import List, Dict, Any
from .agent_registry import AgentRegistry

class AgentDependencyEngine:
    """
    Handles dependency chains between agents.
    """
    def __init__(self, registry: AgentRegistry):
        self.registry = registry

    def resolve_execution_order(self, agent_ids: List[str]) -> List[str]:
        """
        Calculates a deterministic execution order based on agent dependencies.
        Uses a simple topological sort approach.
        """
        # Build dependency graph
        graph = {}
        for aid in agent_ids:
            meta = self.registry.get_metadata(aid)
            deps = meta.get("dependencies", []) if meta else []
            # Only include dependencies that are in the requested set
            graph[aid] = [d for d in deps if d in agent_ids]

        # Topological Sort (simplified)
        ordered = []
        visited = set()
        temp_visited = set()

        def visit(node):
            if node in temp_visited:
                raise ValueError(f"Circular dependency detected involving agent '{node}'")
            if node not in visited:
                temp_visited.add(node)
                for neighbor in graph.get(node, []):
                    visit(neighbor)
                temp_visited.remove(node)
                visited.add(node)
                ordered.append(node)

        for aid in agent_ids:
            if aid not in visited:
                visit(aid)

        return ordered
