from typing import List, Dict, Any, Optional
from datetime import datetime
from pydantic import BaseModel, Field

class CoordinationSession(BaseModel):
    session_id: str
    active_agents: List[str] = Field(default_factory=list)
    event_timeline: List[Dict[str, Any]] = Field(default_factory=list)
    reasoning_history: List[Dict[str, Any]] = Field(default_factory=list)
    conflict_history: List[Dict[str, Any]] = Field(default_factory=list)
    optimization_state: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

class CoordinationSessionManager:
    """
    Manages multi-agent coordination sessions and their lifecycle.
    """
    def __init__(self):
        self._sessions: Dict[str, CoordinationSession] = {}

    def create_session(self, session_id: str) -> CoordinationSession:
        """Creates a new coordination session."""
        session = CoordinationSession(session_id=session_id)
        self._sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> Optional[CoordinationSession]:
        """Retrieves a session by ID."""
        return self._sessions.get(session_id)

    def log_event(self, session_id: str, event: Dict[str, Any]):
        """Logs an event to the session timeline."""
        session = self.get_session(session_id)
        if session:
            event["timestamp"] = datetime.now().isoformat()
            session.event_timeline.append(event)
            session.updated_at = datetime.now()

    def update_optimization_state(self, session_id: str, state: Dict[str, Any]):
        """Updates the optimization state of the session."""
        session = self.get_session(session_id)
        if session:
            session.optimization_state.update(state)
            session.updated_at = datetime.now()

    def list_active_sessions(self) -> List[str]:
        """Lists IDs of all active sessions."""
        return list(self._sessions.keys())
