from typing import Dict, Optional, List
from datetime import datetime
import uuid
from ..models.studio_models import InteriorStudioSession

class InteriorSessionManager:
    """
    Manages Interior AI Studio sessions and their lifecycle.
    """
    def __init__(self):
        self.sessions: Dict[str, InteriorStudioSession] = {}

    def start_session(self, project_id: str) -> InteriorStudioSession:
        session_id = str(uuid.uuid4())
        session = InteriorStudioSession(
            session_id=session_id,
            project_id=project_id
        )
        self.sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> Optional[InteriorStudioSession]:
        return self.sessions.get(session_id)

    def update_session(self, session_id: str, **kwargs):
        if session_id in self.sessions:
            session = self.sessions[session_id]
            for key, value in kwargs.items():
                if hasattr(session, key):
                    setattr(session, key, value)
            session.updated_at = datetime.now()

    def list_active_sessions(self) -> List[InteriorStudioSession]:
        return [s for s in self.sessions.values() if s.status == "ACTIVE"]
