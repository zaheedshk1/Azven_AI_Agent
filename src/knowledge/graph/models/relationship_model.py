from pydantic import BaseModel, Field
from typing import Optional, Any, Dict

class RelationshipModel(BaseModel):
    """
    Represents a directed relationship between two nodes in the semantic graph.
    """
    relationship_id: str = Field(..., description="Unique identifier for the relationship")
    source_node: str = Field(..., description="ID of the source node")
    target_node: str = Field(..., description="ID of the target node")
    relationship_type: str = Field(..., description="Type of relationship (e.g., DEPENDS_ON, AFFECTS, RELATED_TO)")
    description: Optional[str] = Field(None, description="Description of why the relationship exists")
    weight: float = Field(default=1.0, description="Strength or priority of the relationship")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional context for the relationship")

    class Config:
        frozen = True
