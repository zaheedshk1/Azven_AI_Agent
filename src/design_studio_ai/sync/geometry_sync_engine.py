from typing import Dict, Any, List, Optional
from datetime import datetime
from .sync_models import SyncUpdate, SyncUpdateType, SyncConflict, SyncStatus
from .state_versioning import StateVersioningManager
from .incremental_updater import IncrementalGeometryUpdater
from .topology_refresher import TopologyRefresher
from .conflict_detector import SyncConflictDetector
from ..models.studio_models import SymbolicState

class GeometrySyncEngine:
    """
    Central orchestration engine for live geometry synchronization.
    Integrates versioning, incremental updates, topology, and conflict detection.
    """
    def __init__(self):
        self.version_manager = StateVersioningManager()
        self.updater = IncrementalGeometryUpdater()
        self.topology_refresher = TopologyRefresher()
        self.conflict_detector = SyncConflictDetector(self.version_manager)
        self.states: Dict[str, SymbolicState] = {}

    def process_sync_update(self, update: SyncUpdate) -> Dict[str, Any]:
        """
        Main entry point for processing a synchronization update.
        Returns a result dict containing the new state, version, and any conflicts.
        """
        session_id = update.session_id
        
        # 1. Conflict Detection
        current_geo = self.updater.get_geometry(session_id)
        conflicts = self.conflict_detector.detect_conflicts(update, current_geo)
        
        if conflicts and any(c.conflict_type == "STALE_VERSION" for c in conflicts):
            return {
                "success": False,
                "conflicts": [c.model_dump() for c in conflicts],
                "version": self.version_manager.get_current_version(session_id)
            }
            
        # 2. Apply Geometry Update
        if update.update_type == SyncUpdateType.FULL:
            if update.full_geometry:
                self.updater.set_geometry(session_id, update.full_geometry)
            new_geo = self.updater.get_geometry(session_id)
        else:
            new_geo = self.updater.apply_update(update)
            
        # 3. Refresh Topology
        refresh_result = self.topology_refresher.refresh_topology(session_id, new_geo)
        
        # 4. Update Version and State
        new_version = self.version_manager.increment_version(session_id)
        
        state = SymbolicState(
            session_id=session_id,
            geometry=new_geo,
            topology=refresh_result["topology"],
            version=new_version,
            last_modified=datetime.now()
        )
        self.states[session_id] = state
        
        return {
            "success": True,
            "state": state.model_dump(),
            "version": new_version,
            "status": refresh_result["status"],
            "warnings": refresh_result["warnings"],
            "conflicts": [c.model_dump() for c in conflicts]
        }

    def get_session_status(self, session_id: str) -> SyncStatus:
        return SyncStatus(
            session_id=session_id,
            current_version=self.version_manager.get_current_version(session_id),
            last_sync_time=self.version_manager.get_last_update_time(session_id) or datetime.now(),
            is_synchronized=True, # Simplified for now
            pending_events_count=0
        )

    def get_state(self, session_id: str) -> Optional[SymbolicState]:
        return self.states.get(session_id)
