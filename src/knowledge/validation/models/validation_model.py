from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class ValidationIssue(BaseModel):
    issue_type: str  # DUPLICATE, SOURCE_MISSING, VERSION_OUTDATED, INCONSISTENT
    target_id: str
    severity: str
    description: str
    suggested_action: Optional[str] = None

class ValidationModel(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    total_entries_scanned: int
    issues: List[ValidationIssue] = Field(default_factory=list)
    is_valid: bool = True
