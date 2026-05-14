from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class EmbeddingModel(BaseModel):
    """
    Represents a vector embedding for an architectural rule or concept.
    """
    embedding_id: str = Field(..., description="Unique identifier for the embedding")
    rule_id: str = Field(..., description="ID of the source rule or node")
    text: str = Field(..., description="The original text that was embedded")
    vector: List[float] = Field(..., description="The numerical vector representation")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Metadata for filtering and context")
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())

    class Config:
        frozen = True
