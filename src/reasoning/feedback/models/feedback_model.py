from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class FeedbackModel(BaseModel):
    feedback_id: str
    project_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    issue_type: str
    recommendation_id: Optional[str] = None
    action_taken: str # ACCEPTED, REJECTED, MODIFIED
    human_override: bool = False
    alternative_action: Optional[str] = None
    outcome: str # SUCCESS, FAILURE, PARTIAL
    metadata: Dict[str, Any] = Field(default_factory=dict)
