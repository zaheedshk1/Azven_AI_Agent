from pydantic import BaseModel, Field
from typing import List, Dict, Any
from datetime import datetime

class IntegrityModel(BaseModel):
    integrity_score: float  # 0.0 to 1.0
    validated_rules_count: int
    duplicates_count: int
    conflicts_count: int
    resolved_conflicts_count: int
    invalid_sources_count: int
    scan_timestamp: datetime = Field(default_factory=datetime.utcnow)
    certified: bool = False
    details: Dict[str, Any] = Field(default_factory=dict)
