from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class QuestionType(str, Enum):
    SINGLE_CHOICE = "SINGLE_CHOICE"
    MULTI_CHOICE = "MULTI_CHOICE"
    TEXT = "TEXT"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"

class Question(BaseModel):
    id: str
    category: str
    text: str
    type: QuestionType
    options: Optional[List[str]] = None
    conditions: List[Dict[str, Any]] = Field(default_factory=list)
    impact: Dict[str, Any] = Field(default_factory=dict) # Scoring impact
    follow_up_triggers: List[str] = Field(default_factory=list) # IDs of follow-up questions

class Answer(BaseModel):
    question_id: str
    value: Any

class QuestionnaireState(BaseModel):
    session_id: str
    client_id: str
    completed_questions: List[str] = Field(default_factory=list)
    answers: Dict[str, Any] = Field(default_factory=dict)
    current_step: int = 0
    scores: Dict[str, float] = Field(default_factory=dict)
    is_complete: bool = False

class OnboardingTrace(BaseModel):
    id: str
    session_id: str
    timestamp: str
    action: str # e.g., "QUESTION_ASKED", "ANSWER_RECEIVED"
    question_id: Optional[str] = None
    reasoning: List[str] = Field(default_factory=list)
    score_deltas: Dict[str, float] = Field(default_factory=dict)

class ScoringResult(BaseModel):
    lifestyle_confidence: float = 0.0
    luxury_score: float = 0.0
    social_interaction_score: float = 0.0
    privacy_score: float = 0.0
    workspace_intensity: float = 0.0
    storage_demand_score: float = 0.0

class OnboardingStartRequest(BaseModel):
    client_id: Optional[str] = None
    session_id: Optional[str] = None

class AnswerRequest(BaseModel):
    session_id: str
    question_id: str
    answer: Any
