from typing import List, Dict, Any
from ..models.ifc_models import BIMSemanticNode, IFCRelationship, BIMGraph

class BIMGraphBuilder:
    """
    Generates a node-edge graph representation of the building's semantic topology.
    """
    def build_graph(self, nodes: List[BIMSemanticNode], relationships: List[IFCRelationship]) -> BIMGraph:
        # Filter relationships to only those between semantic nodes
        node_ids = {n.entity_ref for n in nodes}
        filtered_edges = []
        for r in relationships:
            if r.relating_id in node_ids and r.related_id in node_ids:
                filtered_edges.append(r)
        
        return BIMGraph(
            nodes=nodes,
            edges=filtered_edges
        )
