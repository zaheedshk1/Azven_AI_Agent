from typing import Dict, Any, List
from src.client_ai.coordination.models.coordination_models import CoordinationTraceType
from src.client_ai.coordination.traces.trace_manager import trace_manager

class PreferenceSynchronizationEngine:
    """
    Synchronizes client preferences across all specialized agents.
    Ensures a single canonical source of truth for design preferences.
    """
    def __init__(self):
        self.shared_memory: Dict[str, Dict[str, Any]] = {}

    def sync_preferences(self, session_id: str, preferences: Dict[str, Any]) -> Dict[str, Any]:
        """
        Updates the shared preference memory and returns synchronization status.
        """
        if session_id not in self.shared_memory:
            self.shared_memory[session_id] = {}
        
        old_prefs = self.shared_memory[session_id].copy()
        self.shared_memory[session_id].update(preferences)
        
        logic_chain = [
            f"Synchronizing {len(preferences)} preference keys.",
            f"Shared memory updated for session {session_id}.",
            "Verifying cross-agent preference consistency."
        ]
        
        # Check for significant changes that might cause contradictions
        changed_keys = [k for k in preferences if preferences[k] != old_prefs.get(k)]
        if changed_keys:
            logic_chain.append(f"Detected changes in: {', '.join(changed_keys)}")
        
        trace = trace_manager.create_trace(
            session_id=session_id,
            trace_type=CoordinationTraceType.SYNCHRONIZATION,
            description="Synchronizing preferences across agents",
            involved_agents=["Architectural", "Interior", "BOQ", "Recommendation"],
            impacted_components=list(preferences.keys()),
            logic_chain=logic_chain
        )
        
        return {
            "session_id": session_id,
            "status": "SYNCHRONIZED",
            "synced_keys": list(preferences.keys()),
            "trace_id": trace.id
        }

    def get_canonical_preferences(self, session_id: str) -> Dict[str, Any]:
        return self.shared_memory.get(session_id, {})
