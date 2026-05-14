from typing import Dict, Optional
from datetime import datetime
from .sync_models import SyncUpdate

class StateVersioningManager:
    """
    Manages versions of the symbolic state for Design Studio sessions.
    Ensures updates are applied in sequence and detects version mismatches.
    """
    def __init__(self):
        self.session_versions: Dict[str, int] = {}
        self.last_updates: Dict[str, datetime] = {}

    def get_current_version(self, session_id: str) -> int:
        return self.session_versions.get(session_id, 0)

    def validate_update(self, update: SyncUpdate) -> bool:
        """
        Validates if the update version matches the expected next version.
        For Phase 23.2, we expect version to be current_version or current_version + 1
        depending on whether it's a retry or a new update.
        """
        current = self.get_current_version(update.session_id)
        # In a strict sequential system, update.version should be current + 1
        # If update.version <= current, it might be a stale update or a re-sync
        return update.version >= current

    def increment_version(self, session_id: str) -> int:
        new_version = self.get_current_version(session_id) + 1
        self.session_versions[session_id] = new_version
        self.last_updates[session_id] = datetime.now()
        return new_version

    def set_version(self, session_id: str, version: int):
        self.session_versions[session_id] = version
        self.last_updates[session_id] = datetime.now()

    def get_last_update_time(self, session_id: str) -> Optional[datetime]:
        return self.last_updates.get(session_id)
