from pydantic import BaseModel, Field
from typing import List, Dict, Any

class FlowAnalysis(BaseModel):
    path_name: str
    nodes: List[str]
    efficiency_score: float # 0.0 to 1.0
    conflicts: List[str] = Field(default_factory=list)
    reasoning: str

class FlowModel(BaseModel):
    overall_flow_score: float
    analyses: List[FlowAnalysis]
