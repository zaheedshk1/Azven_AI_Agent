from typing import List, Dict, Any, Optional
from src.business_ai.semantics.realtime_business_engines import RealTimeBusinessOrchestrator
from src.business_ai.models.business_models import BusinessEventType, LeadProfile
from src.business_ai.services.business_ws_manager import business_ws_manager

class RealTimeBusinessService:
    """Service layer for Real-Time Business Intelligence."""
    def __init__(self):
        self.orchestrator = RealTimeBusinessOrchestrator()

    async def process_event(self, event_type_str: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Processes a live event and broadcasts it via WebSocket."""
        event_type = BusinessEventType(event_type_str)
        results = self.orchestrator.process_live_event(event_type, payload)
        
        # Broadcast the results to live dashboards
        await business_ws_manager.broadcast({
            "type": "BUSINESS_REALTIME_UPDATE",
            "event_type": event_type.value,
            "data": results
        })
        
        return results

    def monitor_conversions(self, conversions: int, total: int) -> Dict[str, Any]:
        profile = self.orchestrator.conversion_monitor.monitor_conversions(conversions, total)
        return profile.model_dump()

    def detect_anomaly(self, source: str, value: float, threshold: float) -> Optional[Dict[str, Any]]:
        anomaly = self.orchestrator.anomaly_detector.detect_anomaly(source, value, threshold)
        return anomaly.model_dump() if anomaly else None

    def get_live_dashboard(self) -> Dict[str, Any]:
        # Synthesize live dashboard state
        from src.business_ai.models.business_models import LiveBusinessDashboardProfile
        dashboard = LiveBusinessDashboardProfile(
            active_leads=150,
            open_proposals_value=2500000,
            today_revenue=50000,
            active_campaigns_count=5,
            global_health_score=85.0
        )
        return dashboard.model_dump()

    def propagate_health(self, scores: Dict[str, float]) -> Dict[str, Any]:
        health = self.orchestrator.health_propagation.propagate_health(scores)
        return health.model_dump()

    def generate_executive_alert(self, title: str, severity: str, action: str) -> Dict[str, Any]:
        alert = self.orchestrator.executive_alert.generate_executive_alert(title, severity, action)
        return alert.model_dump()

    def monitor_revenue(self, actual: float, projected: float) -> Dict[str, Any]:
        revenue = self.orchestrator.revenue_monitor.monitor_revenue(actual, projected)
        return revenue.model_dump()
