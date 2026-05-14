from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
import uuid

class MemoryModel(BaseModel):
    memory_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    knowledge_type: str  # e.g., "RULE", "CONCEPT", "STANDARD"
    source: str
    version: str
    checksum: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    embedding_refs: List[str] = Field(default_factory=list)
    graph_refs: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

    class Config:
        json_schema_extra = {
            "example": {
                "memory_id": "mem_123456",
                "knowledge_type": "RULE",
                "source": "NBC 2016",
                "version": "1.0.0",
                "checksum": "a1b2c3d4",
                "embedding_refs": ["emb_001"],
                "graph_refs": ["node_corridor"],
                "metadata": {"tags": ["architecture", "safety"]}
            }
        }
