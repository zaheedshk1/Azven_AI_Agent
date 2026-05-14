from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

@dataclass
class ParsedQuery:
    original_query: str
    domain: Optional[str] = None
    jurisdiction: Optional[str] = None
    intent: Optional[str] = None
    parameters: Dict[str, Any] = field(default_factory=dict)
    missing_fields: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Rule:
    id: str
    element: str
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    unit: str = ""
    condition: Dict[str, Any] = field(default_factory=dict)
    source: str = "NBC"
    version: str = "2016"
    section: str = ""
    citation: str = ""

@dataclass
class VerdictResult:
    is_allowed: bool
    reason: Optional[str] = None
    applied_rules: List[str] = field(default_factory=list)

@dataclass
class SessionState:
    session_id: str
    domain: Optional[str] = None
    parameters: Dict[str, Any] = field(default_factory=dict)
    turn_count: int = 0
    last_asked_field: Optional[str] = None
    is_complete: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class FinalResponse:
    content: str
    sources: List[str] = field(default_factory=list)
    verdict: Optional[VerdictResult] = None
    explanation: Optional[str] = None
    recommendation: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class StructuredResponse:
    verdict: str
    explanation: str
    recommendation: str
    citations: List[str]
    confidence: str
    version: str
    metadata: Dict[str, Any] = field(default_factory=dict)
