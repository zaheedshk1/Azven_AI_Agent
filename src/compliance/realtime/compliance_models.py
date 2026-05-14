from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Union
from datetime import datetime

class ComplianceViolation(BaseModel):
    violation_id: str
    session_id: str
    rule_id: str
    severity: str  # LOW, MEDIUM, HIGH, CRITICAL
    message: str
    affected_elements: List[str]
    measured_value: Any
    required_value: Any
    citation: str
    recommendation: str
    timestamp: datetime = Field(default_factory=datetime.now)

class RoomRiskScore(BaseModel):
    room_id: str
    score: float  # 0.0 to 1.0 (1.0 is highest risk)
    violation_count: int
    critical_violations: int

class RealtimeComplianceReport(BaseModel):
    session_id: str
    overall_risk_score: float
    active_violations: List[ComplianceViolation]
    room_risk_scores: List[RoomRiskScore]
    last_updated: datetime = Field(default_factory=datetime.now)

class IncrementalComplianceResult(BaseModel):
    session_id: str
    affected_zones: List[str]
    new_violations: List[ComplianceViolation]
    resolved_violations: List[str]  # IDs of violations that were fixed
    current_report: RealtimeComplianceReport
    timestamp: datetime = Field(default_factory=datetime.now)
