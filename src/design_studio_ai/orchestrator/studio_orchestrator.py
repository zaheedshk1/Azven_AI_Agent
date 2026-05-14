import time
from typing import Dict, Any, List, Optional
from ..session.session_manager import StudioSessionManager
from ..events.event_bus import DesignEventBus
from ..sync.geometry_sync_engine import GeometrySyncEngine
from ..sync.sync_models import SyncUpdate, SyncUpdateType, GeometryDelta
from ..tracing.trace_engine import StudioOperationTraceEngine
from ..workflow.dispatcher import AIWorkflowDispatcher
from ..models.studio_models import DesignEvent, StudioSession, SymbolicState
from src.compliance.realtime.realtime_compliance_engine import RealtimeComplianceEngine
from src.recommendation_engine.recommendation_orchestrator import RecommendationOrchestrator

from fastapi import WebSocket
import asyncio

class DesignStudioAIOrchestrator:
    """
    Main orchestration bridge for Design Studio AI.
    Coordinates sessions, events, sync, and AI workflows.
    """
    def __init__(self):
        self.session_manager = StudioSessionManager()
        self.event_bus = DesignEventBus()
        self.sync_engine = GeometrySyncEngine()
        self.compliance_engine = RealtimeComplianceEngine()
        self.recommendation_engine = RecommendationOrchestrator()
        self.trace_engine = StudioOperationTraceEngine()
        self.workflow_dispatcher = AIWorkflowDispatcher()
        
        # WebSocket management
        self.active_websockets: Dict[str, List[WebSocket]] = {}
        
        # Internal wiring
        self._setup_event_handlers()

    def _setup_event_handlers(self):
        """Wires up event bus to internal components."""
        self.event_bus.subscribe("*", self.handle_design_event)
        self.event_bus.subscribe("*", self.workflow_dispatcher.handle_event)
        self.event_bus.subscribe("*", self._update_session_timestamp)
        self.event_bus.subscribe("*", self._broadcast_event)

    async def connect_websocket(self, session_id: str, websocket: WebSocket):
        await websocket.accept()
        if session_id not in self.active_websockets:
            self.active_websockets[session_id] = []
        self.active_websockets[session_id].append(websocket)

    def disconnect_websocket(self, session_id: str, websocket: WebSocket):
        if session_id in self.active_websockets:
            if websocket in self.active_websockets[session_id]:
                self.active_websockets[session_id].remove(websocket)
            if not self.active_websockets[session_id]:
                del self.active_websockets[session_id]

    def _broadcast_event(self, event: DesignEvent):
        """Broadcasts events to connected WebSockets."""
        if event.session_id in self.active_websockets:
            payload = {
                "type": "EVENT",
                "event_type": event.event_type,
                "data": event.model_dump()
            }
            asyncio.create_task(self._send_to_sockets(event.session_id, payload))

    async def _send_to_sockets(self, session_id: str, payload: Dict[str, Any]):
        if session_id in self.active_websockets:
            disconnected = []
            for ws in self.active_websockets[session_id]:
                try:
                    await ws.send_json(payload)
                except Exception:
                    disconnected.append(ws)
            
            for ws in disconnected:
                self.disconnect_websocket(session_id, ws)

    def handle_design_event(self, event: DesignEvent):
        """Handles events and triggers incremental or full sync based on payload."""
        if event.event_type in ["WALL_MOVE", "ROOM_EDIT", "OPENING_UPDATE", "FLOORPLAN_UPLOAD"]:
            payload_geo = event.payload.get("geometry")
            
            # If payload contains 'walls', it's likely a full geometry update (legacy/batch)
            if isinstance(payload_geo, dict) and "walls" in payload_geo:
                update = SyncUpdate(
                    session_id=event.session_id,
                    version=self.sync_engine.version_manager.get_current_version(event.session_id),
                    update_type=SyncUpdateType.FULL,
                    full_geometry=payload_geo
                )
            else:
                # Create incremental update from event
                delta = GeometryDelta(
                    element_id=event.payload.get("id", "UNKNOWN"),
                    element_type=event.payload.get("type", "WALL"),
                    action="MODIFY",
                    new_data=payload_geo,
                    old_data=event.payload.get("old_geometry")
                )
                update = SyncUpdate(
                    session_id=event.session_id,
                    version=self.sync_engine.version_manager.get_current_version(event.session_id),
                    update_type=SyncUpdateType.INCREMENTAL,
                    deltas=[delta]
                )
            
            sync_result = self.sync_engine.process_sync_update(update)
            
            # Phase 23.3: Trigger real-time compliance validation
            if sync_result.get("success"):
                state = sync_result.get("state", {})
                self.compliance_engine.process_incremental_update(
                    update, 
                    state.get("topology", []), 
                    state.get("geometry", {})
                )

    def _update_session_timestamp(self, event: DesignEvent):
        self.session_manager.update_session(event.session_id)

    def start_studio_session(self, project_id: str, user_id: str) -> StudioSession:
        return self.session_manager.start_session(project_id, user_id)

    def process_event(self, event_data: Dict[str, Any]) -> DesignEvent:
        """Processes a design event from the studio."""
        start_time = time.time()
        
        # 1. Capture Event
        event = DesignEvent(**event_data)
        
        # 2. Extract state before (for tracing)
        prev_state = self.sync_engine.get_state(event.session_id)
        prev_data = prev_state.model_dump() if prev_state else {}
        
        # 3. Publish to Event Bus
        self.event_bus.publish(event)
        
        # 4. Extract state after (for tracing)
        new_state = self.sync_engine.get_state(event.session_id)
        new_data = new_state.model_dump() if new_state else {}
        
        # 5. Record Trace
        duration_ms = (time.time() - start_time) * 1000
        self.trace_engine.record_operation(
            session_id=event.session_id,
            operation=event.event_type,
            input_state=prev_data,
            output_state=new_data,
            duration_ms=duration_ms
        )
        
        return event

    def sync_full_state(self, session_id: str, raw_geometry: Dict[str, Any]) -> SymbolicState:
        """Manual full state synchronization."""
        update = SyncUpdate(
            session_id=session_id,
            version=self.sync_engine.version_manager.get_current_version(session_id),
            update_type=SyncUpdateType.FULL,
            full_geometry=raw_geometry
        )
        self.sync_engine.process_sync_update(update)
        return self.sync_engine.get_state(session_id)

    def get_session_info(self, session_id: str) -> Optional[Dict[str, Any]]:
        session = self.session_manager.get_session(session_id)
        if not session: return None
        
        state = self.sync_engine.get_state(session_id)
        traces = self.trace_engine.get_session_traces(session_id)
        
        # Phase 23.4: Generate recommendations for the current state
        recommendations = []
        if state:
            compliance_report = self.compliance_engine.generate_report(session_id)
            rec_report = self.recommendation_engine.analyze_design(
                session_id, state.geometry, state.topology, compliance_report
            )
            recommendations = [r.model_dump() for r in rec_report.recommendations]
        
        return {
            "session": session.model_dump(),
            "state": state.model_dump() if state else None,
            "recommendations": recommendations,
            "trace_count": len(traces)
        }
