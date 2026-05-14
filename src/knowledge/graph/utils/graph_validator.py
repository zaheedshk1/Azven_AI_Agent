from typing import List, Dict, Set
from src.knowledge.graph.engine.semantic_engine import SemanticEngine

class GraphValidator:
    """
    Validator for the architectural semantic knowledge graph.
    """
    def __init__(self, engine: SemanticEngine):
        self.engine = engine

    def validate(self) -> Dict[str, List[str]]:
        """Performs all validation checks."""
        errors = {
            "broken_references": self.check_broken_references(),
            "circular_dependencies": self.check_circular_dependencies(),
            "invalid_relationship_types": self.check_invalid_relationship_types(),
            "duplicate_nodes": self.check_duplicate_nodes()
        }
        return {k: v for k, v in errors.items() if v}

    def check_broken_references(self) -> List[str]:
        """Checks for relationships pointing to non-existent nodes."""
        errors = []
        for rel in self.engine.relationships:
            if rel.source_node not in self.engine.nodes:
                errors.append(f"Relationship {rel.relationship_id}: Source node '{rel.source_node}' not found.")
            if rel.target_node not in self.engine.nodes:
                errors.append(f"Relationship {rel.relationship_id}: Target node '{rel.target_node}' not found.")
        return errors

    def check_circular_dependencies(self) -> List[str]:
        """Detects circular dependencies in the graph (cycles of DEPENDS_ON)."""
        errors = []
        
        def has_cycle(node_id: str, visited: Set[str], stack: Set[str]) -> bool:
            visited.add(node_id)
            stack.add(node_id)
            
            for rel in self.engine._adjacency_list.get(node_id, []):
                if rel.relationship_type == "DEPENDS_ON":
                    target = rel.target_node
                    if target not in visited:
                        if has_cycle(target, visited, stack):
                            return True
                    elif target in stack:
                        return True
            
            stack.remove(node_id)
            return False

        visited = set()
        for node_id in self.engine.nodes:
            if node_id not in visited:
                if has_cycle(node_id, visited, set()):
                    errors.append(f"Circular dependency detected involving node '{node_id}'.")
        
        return errors

    def check_invalid_relationship_types(self) -> List[str]:
        """Checks for relationship types not in the allowed list."""
        allowed_types = {"DEPENDS_ON", "AFFECTS", "RELATED_TO", "REQUIRES", "CONFLICTS_WITH"}
        errors = []
        for rel in self.engine.relationships:
            if rel.relationship_type not in allowed_types:
                errors.append(f"Relationship {rel.relationship_id}: Invalid type '{rel.relationship_type}'.")
        return errors

    def check_duplicate_nodes(self) -> List[str]:
        """
        Checks for nodes with the same name (not ID, which is unique by dict key).
        Note: This is more of a semantic check.
        """
        errors = []
        names = {}
        for node_id, node in self.engine.nodes.items():
            if node.name in names:
                errors.append(f"Duplicate node name found: '{node.name}' (IDs: {names[node.name]}, {node_id})")
            else:
                names[node.name] = node_id
        return errors
