from typing import List, Dict, Any, Optional, Set
from src.knowledge.graph.engine.semantic_engine import SemanticEngine
from src.knowledge.graph.models.node_model import NodeModel

class DependencyEngine:
    """
    Traverses the semantic graph to find rule dependencies and architectural relationships.
    """
    def __init__(self, semantic_engine: Optional[SemanticEngine] = None):
        self.semantic_engine = semantic_engine or SemanticEngine()

    def get_rule_chain(self, start_node_id: str, depth: int = 3) -> List[NodeModel]:
        """
        Traverses the graph to find a chain of related rules/concepts.
        """
        chain = []
        visited = set()
        self._traverse(start_node_id, depth, visited, chain)
        return chain

    def _traverse(self, node_id: str, depth: int, visited: Set[str], chain: List[NodeModel]):
        if depth < 0 or node_id in visited:
            return
        
        node = self.semantic_engine.get_node(node_id)
        if node:
            visited.add(node_id)
            chain.append(node)
            
            # Follow all outgoing relationships
            rels = self.semantic_engine.get_relationships(node_id)
            for rel in rels:
                self._traverse(rel.target_node, depth - 1, visited, chain)

    def get_cause_effect(self, trigger_node_id: str) -> Dict[str, List[str]]:
        """
        Identifies what other nodes are affected by a specific trigger node.
        """
        effects = []
        # Find nodes that have a relationship FROM the trigger node
        for node_id, node in self.semantic_engine.nodes.items():
            # Check relationships originating from trigger_node_id to node_id
            rels = self.semantic_engine.get_relationships(trigger_node_id)
            if any(rel.target_node == node_id for rel in rels):
                effects.append(node.name)
        
        return {
            "cause": self.semantic_engine.get_node(trigger_node_id).name if self.semantic_engine.get_node(trigger_node_id) else trigger_node_id,
            "effects": effects
        }
