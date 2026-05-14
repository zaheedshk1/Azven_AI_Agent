from typing import Dict, Any, List
from src.client_ai.routes.studio_routes import trigger_ui_update

class ClientCoordinationSocketManager:
    """
    Manages real-time coordination updates via WebSockets.
    Synchronizes requirement propagation and optimization updates across the design studio.
    """
    def __init__(self):
        pass

    def notify_propagation(self, session_id: str, propagation_data: Dict[str, Any]):
        """Notifies the UI about a requirement propagation event."""
        trigger_ui_update(session_id, "REQUIREMENT_PROPAGATED", propagation_data)

    def notify_sync(self, session_id: str, sync_data: Dict[str, Any]):
        """Notifies the UI about a preference synchronization event."""
        trigger_ui_update(session_id, "PREFERENCES_SYNCED", sync_data)

    def notify_optimization(self, session_id: str, optimization_data: Dict[str, Any]):
        """Notifies the UI about an optimization cycle start."""
        trigger_ui_update(session_id, "OPTIMIZATION_STARTED", optimization_data)

    def notify_intent_update(self, session_id: str, intent_data: Dict[str, Any]):
        """Notifies the UI about a unified design intent update."""
        trigger_ui_update(session_id, "INTENT_UPDATED", intent_data)

    def notify_conflict_resolution(self, session_id: str, conflict_data: List[Dict[str, Any]]):
        """Notifies the UI about resolved agent conflicts."""
        trigger_ui_update(session_id, "CONFLICTS_RESOLVED", conflict_data)

# Global singleton
coordination_socket_manager = ClientCoordinationSocketManager()
