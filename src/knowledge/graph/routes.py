from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional, Dict, Any
from src.knowledge.graph.engine.semantic_engine import SemanticEngine
from src.knowledge.graph.utils.graph_validator import GraphValidator
from src.knowledge.graph.models.node_model import NodeModel
from src.knowledge.graph.models.relationship_model import RelationshipModel

router = APIRouter(prefix="/graph", tags=["Knowledge Graph"])
engine = SemanticEngine()

@router.get("/nodes", response_model=List[NodeModel])
async def get_nodes():
    """Returns all nodes in the knowledge graph."""
    return list(engine.nodes.values())

@router.get("/node/{node_id}", response_model=NodeModel)
async def get_node(node_id: str):
    """Returns a specific node by its ID."""
    node = engine.get_node(node_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Node {node_id} not found")
    return node

@router.get("/relationships", response_model=List[RelationshipModel])
async def get_relationships(source_node: Optional[str] = None):
    """Returns all relationships, optionally filtered by source node."""
    return engine.get_relationships(source_node)

@router.get("/dependencies/{node_id}", response_model=List[NodeModel])
async def get_dependencies(node_id: str):
    """Returns nodes that the given node depends on."""
    if node_id not in engine.nodes:
        raise HTTPException(status_code=404, detail=f"Node {node_id} not found")
    return engine.get_dependencies(node_id)

@router.get("/related/{node_id}", response_model=List[NodeModel])
async def get_related(node_id: str):
    """Returns all nodes directly connected to the given node."""
    if node_id not in engine.nodes:
        raise HTTPException(status_code=404, detail=f"Node {node_id} not found")
    return engine.get_related_rules(node_id)

@router.get("/path")
async def find_path(source: str, target: str, max_depth: int = 5):
    """Finds all paths between two nodes."""
    paths = engine.find_connection_path(source, target, max_depth)
    return {"source": source, "target": target, "paths": paths}

@router.get("/validate")
async def validate_graph():
    """Performs validation checks on the graph."""
    validator = GraphValidator(engine)
    errors = validator.validate()
    return {"status": "valid" if not errors else "invalid", "errors": errors}
