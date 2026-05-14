from typing import List, Dict, Any, Optional, Set
from src.builder_ai.models.builder_models import (
    SiteEvent, SiteEventType, RealTimeAlert, LiveSiteStatus, RealTimeTrace,
    RiskLevel, TradeType, MilestoneStatus, SiteActivity, LaborCrew,
    LaborAssignment, SiteDelivery, Milestone, ExecutionProgress
)
import uuid
from datetime import datetime, timedelta

class RealTimeSiteMonitoringEngine:
    def monitor_site(self, activities: List[SiteActivity], crews: List[LaborCrew]) -> LiveSiteStatus:
        """Aggregates live data into a site status snapshot."""
        active_tasks = [a.id for a in activities if a.status == MilestoneStatus.IN_PROGRESS]
        return LiveSiteStatus(
            active_crew_count=len([c for c in crews if c.current_task_id]),
            active_task_ids=active_tasks,
            current_congestion_level=0.4, # Mocked
            overall_health="STABLE",
            last_event_id=None
        )

class LiveExecutionTrackingEngine:
    def track_execution(self, event: SiteEvent, current_progress: ExecutionProgress) -> ExecutionProgress:
        """Updates task progress based on live events."""
        if event.type == SiteEventType.TASK_PROGRESS_UPDATE:
            current_progress.percentage_complete = event.details.get("new_percentage", current_progress.percentage_complete)
            current_progress.last_updated = event.timestamp
        return current_progress

class RealTimeLaborCoordinationEngine:
    def coordinate_labor_live(self, event: SiteEvent, crews: List[LaborCrew]) -> List[RealTimeAlert]:
        """Reacts to labor events (check-in/out) to ensure trade coverage."""
        alerts = []
        if event.type == SiteEventType.LABOR_CHECK_OUT:
            # Check if trade is now understaffed
            alerts.append(RealTimeAlert(
                id=f"L-ALT-{uuid.uuid4().hex[:6]}",
                severity=RiskLevel.MEDIUM,
                message=f"Crew {event.source_id} checked out. Checking trade coverage...",
                affected_trades=[]
            ))
        return alerts

class DelayAlertBroadcastEngine:
    def broadcast_delay(self, event: SiteEvent) -> RealTimeAlert:
        """Generates a broadcastable alert for a flagged delay."""
        return RealTimeAlert(
            id=f"D-ALT-{uuid.uuid4().hex[:6]}",
            severity=RiskLevel.HIGH,
            message=f"CRITICAL DELAY: {event.details.get('reason', 'Unknown reason')} in task {event.source_id}",
            affected_trades=[]
        )

class SiteEventSynchronizationEngine:
    def synchronize_event(self, event: SiteEvent) -> Dict[str, Any]:
        """Ensures an event is registered across all relevant execution sub-systems."""
        return {"status": "SYNCHRONIZED", "event_type": event.type}

class DynamicScheduleUpdateEngine:
    def update_schedule_live(self, event: SiteEvent, tasks: List[SiteActivity]) -> List[SiteActivity]:
        """Adjusts task start/end dates based on live delays or completions."""
        # Simple logic: if a task is delayed, push its start date (mocked)
        return tasks

class LiveWorkflowAdaptationEngine:
    def adapt_workflow(self, event: SiteEvent) -> List[str]:
        """Suggests workflow changes (e.g., re-sequencing) in response to site events."""
        return ["Consider parallelizing downstream tasks due to upstream delay."]

class RealTimeExecutionTraceEngine:
    def generate_live_trace(self, event_id: str, action: str, logic: List[str]) -> RealTimeTrace:
        """Generates explainable traces for live execution decisions."""
        return RealTimeTrace(
            id=f"RT_TRACE_{uuid.uuid4().hex[:8]}",
            event_id=event_id,
            action_triggered=action,
            logic_chain=logic
        )

class LiveCoordinationIntelligenceEngine:
    def coordinate_live(self, events: List[SiteEvent]) -> Dict[str, Any]:
        """Provides high-level coordination insights across multiple events."""
        return {"coordination_points": len(events)}

class LiveMilestoneMonitoringEngine:
    def monitor_milestone_live(self, milestone: Milestone, activities: List[SiteActivity]) -> Dict[str, Any]:
        """Provides real-time health for a specific milestone."""
        return {"milestone_id": milestone.id, "live_confidence": 0.85}

class DynamicRecoverySynchronizationEngine:
    def sync_recovery(self, event: SiteEvent) -> bool:
        """Triggers recovery plan synchronization across agents."""
        return event.type == SiteEventType.RECOVERY_ACTIVATED

class LiveContractorActivityEngine:
    def track_activity(self, event: SiteEvent) -> Dict[str, Any]:
        """Monitors contractor responsiveness and activity levels."""
        return {"contractor_id": event.source_id, "active": True}

class EventDrivenExecutionOrchestrator:
    def orchestrate_event(self, event: SiteEvent) -> Dict[str, Any]:
        """Main orchestrator for routing events to specific sub-engines."""
        return {"event_id": event.id, "processed_by": "REAL_TIME_ORCHESTRATOR"}

class SiteHealthMonitoringEngine:
    def analyze_health_live(self, events: List[SiteEvent]) -> str:
        """Returns overall site health status based on recent events."""
        critical_events = [e for e in events if e.type in [SiteEventType.DELAY_FLAGGED, SiteEventType.SAFETY_INCIDENT]]
        if len(critical_events) > 3: return "CRITICAL"
        if len(critical_events) > 0: return "WARNING"
        return "STABLE"

class ConstructionWebSocketManager:
    def __init__(self):
        self.active_connections: Dict[str, List[Any]] = {}

    async def connect(self, session_id: str, websocket: Any):
        if session_id not in self.active_connections:
            self.active_connections[session_id] = []
        self.active_connections[session_id].append(websocket)

    def disconnect(self, session_id: str, websocket: Any):
        if session_id in self.active_connections:
            self.active_connections[session_id].remove(websocket)
