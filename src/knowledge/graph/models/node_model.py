from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any

class NodeModel(BaseModel):
    """
    Represents a node in the architectural semantic knowledge graph.
    """
    node_id: str = Field(..., description="Unique identifier for the node")
    node_type: str = Field(..., description="Type of node (e.g., OCCUPANCY, FIRE_SAFETY, CORRIDOR)")
    name: str = Field(..., description="Human-readable name of the concept")
    description: Optional[str] = Field(None, description="Detailed description of the concept")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional properties and context")
    tags: List[str] = Field(default_factory=list, description="Tags for categorization and search")

    class Config:
        frozen = True
