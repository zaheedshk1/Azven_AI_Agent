from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class AuditLog(BaseModel):
    audit_id: str
    project_id: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    action: str
    modules_activated: List[str]
    decision_path: List[str]
    confidence_score: float
    conflict_resolved: bool = False
    metadata: Dict[str, Any] = Field(default_factory=dict)
