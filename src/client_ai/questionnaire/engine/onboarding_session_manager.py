from typing import Dict, Optional, List
from datetime import datetime
import uuid
from src.client_ai.models.questionnaire_models import QuestionnaireState, OnboardingTrace

class OnboardingSessionManager:
    """Manages multi-user onboarding sessions."""

    def __init__(self):
        self._sessions: Dict[str, QuestionnaireState] = {}

    def start_session(self, client_id: str) -> str:
        session_id = str(uuid.uuid4())
        state = QuestionnaireState(session_id=session_id, client_id=client_id)
        self._sessions[session_id] = state
        return session_id

    def get_state(self, session_id: str) -> Optional[QuestionnaireState]:
        return self._sessions.get(session_id)

    def list_sessions(self) -> List[str]:
        return list(self._sessions.keys())

class QuestionnaireTraceEngine:
    """Generates symbolic traces for onboarding decisions."""

    def create_trace(self, session_id: str, action: str, question_id: Optional[str] = None, reasoning: List[str] = None) -> OnboardingTrace:
        return OnboardingTrace(
            id=str(uuid.uuid4()),
            session_id=session_id,
            timestamp=datetime.now().isoformat(),
            action=action,
            question_id=question_id,
            reasoning=reasoning or []
        )
