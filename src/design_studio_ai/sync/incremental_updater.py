from typing import Dict, Any, List, Optional
from .sync_models import SyncUpdate, GeometryDelta

class IncrementalGeometryUpdater:
    """
    Handles partial geometry updates by applying deltas to the current state.
    Maintains the 'ground truth' geometry for each session.
    """
    def __init__(self):
        self.session_geometry: Dict[str, Dict[str, Any]] = {}

    def get_geometry(self, session_id: str) -> Dict[str, Any]:
        if session_id not in self.session_geometry:
            self.session_geometry[session_id] = {"walls": [], "openings": []}
        return self.session_geometry[session_id]

    def set_geometry(self, session_id: str, geometry: Dict[str, Any]):
        self.session_geometry[session_id] = geometry

    def apply_update(self, update: SyncUpdate) -> Dict[str, Any]:
        """Applies deltas from a SyncUpdate to the session's geometry."""
        current_geo = self.get_geometry(update.session_id)
        
        for delta in update.deltas:
            target_list = "walls" if delta.element_type == "WALL" else "openings"
            if target_list not in current_geo:
                current_geo[target_list] = []
                
            if delta.action == "ADD":
                if delta.new_data:
                    current_geo[target_list].append(delta.new_data)
            elif delta.action == "DELETE":
                # Assuming old_data contains identifying info or we match exactly
                if delta.old_data in current_geo[target_list]:
                    current_geo[target_list].remove(delta.old_data)
            elif delta.action == "MODIFY":
                if delta.old_data in current_geo[target_list]:
                    idx = current_geo[target_list].index(delta.old_data)
                    if delta.new_data:
                        current_geo[target_list][idx] = delta.new_data
        
        return current_geo
