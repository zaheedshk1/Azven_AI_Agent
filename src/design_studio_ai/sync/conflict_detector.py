from typing import List, Optional, Dict, Any
from .sync_models import SyncUpdate, SyncConflict, SyncUpdateType
from .state_versioning import StateVersioningManager

class SyncConflictDetector:
    """
    Detects versioning and geometric conflicts during synchronization.
    Ensures the integrity of the design state.
    """
    def __init__(self, version_manager: StateVersioningManager):
        self.version_manager = version_manager

    def detect_conflicts(self, update: SyncUpdate, current_geometry: Dict[str, Any]) -> List[SyncConflict]:
        conflicts = []
        
        # 1. Check for stale version
        current_version = self.version_manager.get_current_version(update.session_id)
        if update.version < current_version:
            conflicts.append(SyncConflict(
                session_id=update.session_id,
                conflict_type="STALE_VERSION",
                message=f"Update version {update.version} is behind current version {current_version}.",
                conflicting_elements=[],
                resolution_suggestion="Pull latest state and re-apply changes."
            ))
            
        # 2. Basic geometric sanity checks (Phase 23.2)
        # For now, we look for obvious duplicates or empty deltas in incremental updates
        if update.update_type == SyncUpdateType.INCREMENTAL and not update.deltas:
            conflicts.append(SyncConflict(
                session_id=update.session_id,
                conflict_type="EMPTY_UPDATE",
                message="Incremental update contains no deltas.",
                conflicting_elements=[],
                resolution_suggestion="Ensure changes are correctly captured before syncing."
            ))

        # Advanced geometric checks would integrate with Geometry Engine's warnings
        return conflicts
