from typing import List, Dict, Any, Optional
from src.business_ai.models.business_models import (
    LiveCRMEventProfile, RealtimeCampaignAnalyticsProfile, LeadEventProfile,
    LiveConversionProfile, DynamicPriorityProfile, RealtimeCommunicationProfile,
    CampaignAlertProfile, LiveBusinessDashboardProfile, KPIPropagationProfile,
    BusinessEventStreamProfile, ExecutiveAlertProfile, LiveRevenueProfile,
    RealtimeAnomalyProfile, BusinessRealtimeTrace, LiveBusinessHealthProfile,
    BusinessEventType, BusinessHealthStatus, LeadProfile, CRMStage, LeadPriority,
    LeadStatus, LeadTemperature, ProjectCategory, MarketingChannel
)
import uuid
from datetime import datetime, timedelta

class LiveCRMUpdateEngine:
    """Intelligently monitors and processes realtime CRM events."""
    def process_crm_event(self, lead: LeadProfile, event_type: str, description: str) -> LiveCRMEventProfile:
        impact = 0.5
        if event_type == "PROPOSAL_ACCEPTED": impact = 0.9
        elif event_type == "INACTIVITY_TRIGGER": impact = 0.7
        
        return LiveCRMEventProfile(
            id=f"CRM_EV_{uuid.uuid4().hex[:8]}",
            lead_id=lead.id,
            event_type=event_type,
            description=description,
            impact_score=impact
        )

class RealtimeCampaignAnalyticsEngine:
    """Monitors live campaign performance and engagement spikes."""
    def analyze_campaign_realtime(self, campaign_id: str, data: Dict[str, Any]) -> RealtimeCampaignAnalyticsProfile:
        spike = data.get("clicks", 0) > 100 # Example spike threshold
        return RealtimeCampaignAnalyticsProfile(
            campaign_id=campaign_id,
            active_clicks=data.get("clicks", 0),
            live_conversions=data.get("conversions", 0),
            spend_velocity=data.get("spend", 0.0) / 1.0, # spend per hour mock
            engagement_spike_detected=spike,
            platform_performance=data.get("platform_stats", {"INSTAGRAM": 0.8, "FACEBOOK": 0.2})
        )

class LiveConversionMonitoringEngine:
    """Tracks realtime conversion counts and rates."""
    def monitor_conversions(self, conversions: int, total_leads: int) -> LiveConversionProfile:
        rate = (conversions / total_leads) if total_leads > 0 else 0.0
        return LiveConversionProfile(
            period="LIVE_HOUR",
            conversions_count=conversions,
            conversion_rate=rate,
            trend="RISING" if rate > 0.1 else "STABLE",
            last_conversion_at=datetime.now().isoformat()
        )

class DynamicClientPriorityEngine:
    """Dynamically updates lead/client priority based on live events."""
    def update_priority(self, lead: LeadProfile, reason: str) -> DynamicPriorityProfile:
        old = lead.priority.value
        new = LeadPriority.CRITICAL if "immediate" in reason.lower() else lead.priority.value
        
        return DynamicPriorityProfile(
            subject_id=lead.id,
            subject_type="LEAD",
            old_priority=old,
            new_priority=new,
            reasoning=reason
        )

class RealtimeCommunicationSyncEngine:
    """Synchronizes live communication events and sentiment."""
    def sync_communication(self, lead_id: str, channel: str, sentiment: float) -> RealtimeCommunicationProfile:
        from src.business_ai.models.business_models import CommunicationChannel
        return RealtimeCommunicationProfile(
            lead_id=lead_id,
            channel=CommunicationChannel(channel),
            direction="INBOUND",
            sentiment=sentiment,
            response_time_seconds=120
        )

class CampaignAlertBroadcastEngine:
    """Generates and broadcasts campaign-specific alerts."""
    def generate_alert(self, campaign_id: str, alert_type: str, severity: str) -> CampaignAlertProfile:
        return CampaignAlertProfile(
            id=f"CAMP_AL_{uuid.uuid4().hex[:8]}",
            campaign_id=campaign_id,
            alert_type=alert_type,
            severity=severity,
            message=f"Campaign {campaign_id} triggered {alert_type} alert."
        )

class RealtimeKPIPropagationEngine:
    """Calculates and propagates live KPI updates."""
    def propagate_kpi(self, name: str, old_val: float, new_val: float) -> KPIPropagationProfile:
        change = ((new_val - old_val) / old_val * 100) if old_val != 0 else 0.0
        return KPIPropagationProfile(
            kpi_name=name,
            old_value=old_val,
            new_value=new_val,
            change_percentage=change,
            logic_chain=[f"Realtime recalculation for {name} based on live event stream."]
        )

class LiveEngagementMonitoringEngine:
    """Monitors live engagement levels across all segments."""
    def monitor_engagement(self, session_count: int) -> float:
        return min(session_count / 1000.0, 1.0) # Mock engagement score

class RealtimeRevenueMonitoringEngine:
    """Tracks live revenue and variance from projections."""
    def monitor_revenue(self, actual: float, projected: float) -> LiveRevenueProfile:
        return LiveRevenueProfile(
            projected_today=projected,
            actual_today=actual,
            variance=actual - projected,
            top_contributing_leads=["LEAD_001", "LEAD_005"]
        )

class LiveAnomalyDetectionEngine:
    """Instantly detects business anomalies from live streams."""
    def detect_anomaly(self, source: str, metric_value: float, threshold: float) -> Optional[RealtimeAnomalyProfile]:
        if metric_value < threshold:
            return RealtimeAnomalyProfile(
                id=f"ANOM_{uuid.uuid4().hex[:8]}",
                source=source,
                anomaly_type="SUDDEN_DROP",
                deviation_score=abs(metric_value - threshold) / threshold,
                description=f"Significant drop detected in {source}.",
                impact="CRITICAL"
            )
        return None

class LiveExecutiveAlertEngine:
    """Generates realtime executive alerts for major events."""
    def generate_executive_alert(self, title: str, severity: str, action: str) -> ExecutiveAlertProfile:
        return ExecutiveAlertProfile(
            id=f"EXEC_AL_{uuid.uuid4().hex[:8]}",
            title=title,
            description=f"System detected {title} requiring immediate executive attention.",
            severity=severity,
            required_action=action
        )

class RealtimeGrowthForecastEngine:
    """Predictive modeling for short-term growth based on live data."""
    def forecast_growth(self, current_rate: float) -> float:
        return current_rate * 1.05 # Mock 5% growth projection

class LiveBusinessHealthPropagationEngine:
    """Calculates and propagates live business health status."""
    def propagate_health(self, scores: Dict[str, float]) -> LiveBusinessHealthProfile:
        avg_score = sum(scores.values()) / len(scores) if scores else 0.0
        status = BusinessHealthStatus.STABLE
        if avg_score > 80: status = BusinessHealthStatus.HIGH_GROWTH
        elif avg_score < 40: status = BusinessHealthStatus.CRITICAL
        
        return LiveBusinessHealthProfile(
            overall_status=status,
            health_score=avg_score,
            segment_health=scores,
            critical_alerts_count=0
        )

class BusinessEventStreamingEngine:
    """Orchestrates the streaming of business events."""
    def stream_event(self, event_type: BusinessEventType, payload: Dict[str, Any]) -> BusinessEventStreamProfile:
        return BusinessEventStreamProfile(
            id=f"STRM_{uuid.uuid4().hex[:8]}",
            event_type=event_type,
            payload=payload,
            trace_id=f"TRC_{uuid.uuid4().hex[:8]}"
        )

class BusinessRealtimeTraceEngine:
    """Generates explainable traces for realtime intelligence."""
    def generate_trace(self, event_id: str, logic: List[str], engines: List[str]) -> BusinessRealtimeTrace:
        return BusinessRealtimeTrace(
            id=f"RT_TRC_{uuid.uuid4().hex[:8]}",
            event_id=event_id,
            logic_chain=logic,
            involved_engines=engines
        )

class RealTimeBusinessOrchestrator:
    """Unified master orchestrator for all realtime business intelligence."""
    def __init__(self):
        self.crm_update = LiveCRMUpdateEngine()
        self.campaign_analytics = RealtimeCampaignAnalyticsEngine()
        self.conversion_monitor = LiveConversionMonitoringEngine()
        self.priority_engine = DynamicClientPriorityEngine()
        self.comm_sync = RealtimeCommunicationSyncEngine()
        self.campaign_alert = CampaignAlertBroadcastEngine()
        self.kpi_propagation = RealtimeKPIPropagationEngine()
        self.engagement_monitor = LiveEngagementMonitoringEngine()
        self.revenue_monitor = RealtimeRevenueMonitoringEngine()
        self.anomaly_detector = LiveAnomalyDetectionEngine()
        self.executive_alert = LiveExecutiveAlertEngine()
        self.growth_forecast = RealtimeGrowthForecastEngine()
        self.health_propagation = LiveBusinessHealthPropagationEngine()
        self.event_streaming = BusinessEventStreamingEngine()
        self.trace_engine = BusinessRealtimeTraceEngine()

    def process_live_event(self, event_type: BusinessEventType, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Main entry point for processing and orchestrating live business events."""
        stream = self.event_streaming.stream_event(event_type, payload)
        logic = [f"Received live {event_type.value} event.", "Initiating orchestration pipeline."]
        engines = ["BusinessEventStreamingEngine"]
        
        results = {"event_stream": stream.model_dump()}
        
        if event_type == BusinessEventType.CRM_EVENT:
            # Mocking lead fetch for CRM event
            lead = LeadProfile(
                id=payload.get("lead_id", "MOCK_LEAD"),
                name="Live Lead",
                status=LeadStatus.NEW,
                priority=LeadPriority.MEDIUM,
                temperature=LeadTemperature.WARM,
                category=ProjectCategory.RESIDENTIAL_APARTMENT,
                source=MarketingChannel.WEBSITE
            )
            crm_profile = self.crm_update.process_crm_event(lead, payload.get("sub_type", "UPDATE"), payload.get("desc", ""))
            results["crm_profile"] = crm_profile.model_dump()
            engines.append("LiveCRMUpdateEngine")
            logic.append("Processed live CRM event and updated lead profile state.")
            
        elif event_type == BusinessEventType.KPI_UPDATE:
            kpi_profile = self.kpi_propagation.propagate_kpi(
                payload.get("name", "conversion_rate"),
                payload.get("old", 0.0),
                payload.get("new", 0.0)
            )
            results["kpi_profile"] = kpi_profile.model_dump()
            engines.append("RealtimeKPIPropagationEngine")
            logic.append(f"Propagated realtime KPI update for {payload.get('name')}.")
            
        # Generic anomaly check for all events
        anomaly = self.anomaly_detector.detect_anomaly(event_type.value, payload.get("value", 100), payload.get("threshold", 10))
        if anomaly:
            results["anomaly"] = anomaly.model_dump()
            exec_alert = self.executive_alert.generate_executive_alert("Business Anomaly Detected", "HIGH", "Review Live Dashboard")
            results["executive_alert"] = exec_alert.model_dump()
            engines.extend(["LiveAnomalyDetectionEngine", "LiveExecutiveAlertEngine"])
            logic.append("Anomaly detected in event stream, triggered executive alert.")

        trace = self.trace_engine.generate_trace(stream.id, logic, engines)
        results["trace"] = trace.model_dump()
        
        return results
