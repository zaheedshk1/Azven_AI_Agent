from typing import Dict, Any, Optional
import uuid
from ..models.collaboration_models import CollaborationSession

class AgentSessionManager:
    """
    Manages active collaboration sessions and their respective shared memories.
    """
    def __init__(self):
        self._sessions: Dict[str, CollaborationSession] = {}

    def start_session(self) -> str:
        session_id = str(uuid.uuid4())
        self._sessions[session_id] = CollaborationSession(
            session_id=session_id,
            memory={},
            active_tasks=[]
        )
        return session_id

    def get_session(self, session_id: str) -> Optional[CollaborationSession]:
        return self._sessions.get(session_id)

    def update_session_memory(self, session_id: str, key: str, value: Any):
        if session_id in self._sessions:
            self._sessions[session_id].memory[key] = value

    def end_session(self, session_id: str):
        if session_id in self._sessions:
            del self._sessions[session_id]
