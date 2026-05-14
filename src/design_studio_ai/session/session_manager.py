import uuid
from datetime import datetime
from typing import Dict, Optional
from ..models.studio_models import StudioSession

class StudioSessionManager:
    """
    Manages live Design Studio sessions.
    Responsible for session lifecycle and persistence hooks.
    """
    def __init__(self):
        # In-memory session storage (Phase 23.1)
        # Production would use Redis or DB
        self.sessions: Dict[str, StudioSession] = {}

    def start_session(self, project_id: str, user_id: str) -> StudioSession:
        session_id = str(uuid.uuid4())
        session = StudioSession(
            session_id=session_id,
            project_id=project_id,
            user_id=user_id
        )
        self.sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> Optional[StudioSession]:
        return self.sessions.get(session_id)

    def update_session(self, session_id: str):
        if session_id in self.sessions:
            self.sessions[session_id].last_update = datetime.now()

    def close_session(self, session_id: str):
        if session_id in self.sessions:
            self.sessions[session_id].status = "CLOSED"
            # Persistence hooks would be called here
            
    def list_active_sessions(self) -> Dict[str, StudioSession]:
        return {k: v for k, v in self.sessions.items() if v.status == "ACTIVE"}
