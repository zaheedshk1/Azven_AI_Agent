from typing import Dict, Any, List, Optional
from datetime import datetime
from ..models.studio_models import SymbolicState, DesignEvent
from src.spatial.geometry.geometry_orchestrator import GeometryOrchestrator

class GeometrySyncBridge:
    """
    Synchronizes Design Studio geometry with the AI symbolic state.
    Hooks into the Geometry Engine (Phase 22).
    """
    def __init__(self):
        self.geometry_orchestrator = GeometryOrchestrator()
        self.states: Dict[str, SymbolicState] = {}

    def sync_geometry(self, session_id: str, raw_geometry: Dict[str, Any]) -> SymbolicState:
        """
        Synchronizes raw geometry from the studio and updates the symbolic state.
        Triggers topology refresh hooks.
        """
        # 1. Analyze spatial structure using Phase 22 Geometry Engine
        analysis = self.geometry_orchestrator.analyze_spatial_structure(raw_geometry)
        
        # 2. Extract topology from analysis
        topology = [rel.model_dump() for rel in analysis.topology]
        
        # 3. Update or create symbolic state
        if session_id in self.states:
            state = self.states[session_id]
            state.geometry = raw_geometry
            state.topology = topology
            state.version += 1
            state.last_modified = datetime.now()
        else:
            state = SymbolicState(
                session_id=session_id,
                geometry=raw_geometry,
                topology=topology
            )
            self.states[session_id] = state
            
        return state

    def get_state(self, session_id: str) -> Optional[SymbolicState]:
        return self.states.get(session_id)

    def handle_design_event(self, event: DesignEvent):
        """Hook for DesignEventBus to trigger partial syncs."""
        # For Phase 23.1, we perform a full sync on any geometry change event
        if event.event_type in ["WALL_MOVE", "ROOM_EDIT", "OPENING_UPDATE", "FLOORPLAN_UPLOAD"]:
            self.sync_geometry(event.session_id, event.payload.get("geometry", {}))
