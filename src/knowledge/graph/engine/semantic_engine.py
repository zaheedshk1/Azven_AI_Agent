import json
import os
from typing import List, Dict, Optional, Set
from src.knowledge.graph.models.node_model import NodeModel
from src.knowledge.graph.models.relationship_model import RelationshipModel

class SemanticEngine:
    """
    Engine for managing and querying the architectural semantic knowledge graph.
    """
    def __init__(self, graph_data_path: str = "src/knowledge/data/graph/semantic_graph.json"):
        self.graph_data_path = graph_data_path
        self.nodes: Dict[str, NodeModel] = {}
        self.relationships: List[RelationshipModel] = []
        self._adjacency_list: Dict[str, List[RelationshipModel]] = {}
        self.load_graph()

    def load_graph(self):
        """Loads graph data from the JSON file."""
        if not os.path.exists(self.graph_data_path):
            return

        with open(self.graph_data_path, 'r') as f:
            data = json.load(f)

        for node_data in data.get("nodes", []):
            node = NodeModel(**node_data)
            self.nodes[node.node_id] = node
            self._adjacency_list[node.node_id] = []

        for rel_data in data.get("relationships", []):
            rel = RelationshipModel(**rel_data)
            self.relationships.append(rel)
            if rel.source_node in self._adjacency_list:
                self._adjacency_list[rel.source_node].append(rel)

    def get_node(self, node_id: str) -> Optional[NodeModel]:
        """Returns a node by its ID."""
        return self.nodes.get(node_id)

    def get_relationships(self, source_node_id: Optional[str] = None) -> List[RelationshipModel]:
        """Returns relationships, optionally filtered by source node."""
        if source_node_id:
            return self._adjacency_list.get(source_node_id, [])
        return self.relationships

    def get_dependencies(self, node_id: str) -> List[NodeModel]:
        """Returns nodes that the given node depends on (target nodes of DEPENDS_ON relationships)."""
        dependencies = []
        for rel in self._adjacency_list.get(node_id, []):
            if rel.relationship_type == "DEPENDS_ON":
                dep_node = self.get_node(rel.target_node)
                if dep_node:
                    dependencies.append(dep_node)
        return dependencies

    def get_related_rules(self, node_id: str) -> List[NodeModel]:
        """Returns all nodes directly connected to the given node."""
        related = []
        # Outgoing
        for rel in self._adjacency_list.get(node_id, []):
            target = self.get_node(rel.target_node)
            if target:
                related.append(target)
        
        # Incoming
        for rel in self.relationships:
            if rel.target_node == node_id:
                source = self.get_node(rel.source_node)
                if source and source not in related:
                    related.append(source)
                    
        return related

    def find_connection_path(self, source_id: str, target_id: str, max_depth: int = 5) -> List[List[str]]:
        """Finds all paths between two nodes up to a certain depth using BFS."""
        if source_id not in self.nodes or target_id not in self.nodes:
            return []

        paths = []
        queue = [(source_id, [source_id])]

        while queue:
            (current_node, path) = queue.pop(0)
            if len(path) > max_depth:
                continue

            for rel in self._adjacency_list.get(current_node, []):
                next_node = rel.target_node
                if next_node == target_id:
                    paths.append(path + [next_node])
                elif next_node not in path:
                    queue.append((next_node, path + [next_node]))
        
        return paths

    def register_node(self, node: NodeModel):
        """Dynamically registers a new node."""
        self.nodes[node.node_id] = node
        if node.node_id not in self._adjacency_list:
            self._adjacency_list[node.node_id] = []

    def register_relationship(self, relationship: RelationshipModel):
        """Dynamically registers a new relationship."""
        self.relationships.append(relationship)
        if relationship.source_node in self._adjacency_list:
            self._adjacency_list[relationship.source_node].append(relationship)
        else:
            self._adjacency_list[relationship.source_node] = [relationship]
