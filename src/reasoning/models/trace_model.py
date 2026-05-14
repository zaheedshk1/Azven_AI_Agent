from pydantic import BaseModel, Field
from typing import List, Dict, Any

class TraceModel(BaseModel):
    trace_id: str
    decision_chain: List[str]
    traversed_rules: List[str]
    traversed_nodes: List[str]
    metadata: Dict[str, Any] = Field(default_factory=dict)
