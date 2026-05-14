from typing import List, Dict, Any, Optional
from src.business_ai.semantics.analytics_engines import ExecutiveAnalyticsOrchestratorEngine

class AnalyticsService:
    """Service layer for Business Analytics and Conversion Intelligence."""
    def __init__(self):
        self.orchestrator = ExecutiveAnalyticsOrchestratorEngine()

    def analyze_conversion(self) -> Dict[str, Any]:
        return self.orchestrator.conversion.analyze_conversion().model_dump()

    def forecast_revenue(self, period: str) -> Dict[str, Any]:
        return self.orchestrator.revenue.forecast_revenue(period).model_dump()

    def calculate_campaign_roi(self, campaign_id: str) -> Dict[str, Any]:
        return self.orchestrator.roi.calculate_roi(campaign_id).model_dump()

    def analyze_funnel(self) -> Dict[str, Any]:
        return self.orchestrator.funnel.analyze_funnel().model_dump()

    def get_business_health(self) -> Dict[str, Any]:
        return self.orchestrator.health.score_health().model_dump()

    def predict_growth(self) -> Dict[str, Any]:
        return self.orchestrator.growth.predict_growth().model_dump()

    def get_kpi_dashboard(self) -> Dict[str, Any]:
        return self.orchestrator.kpi.calculate_kpis().model_dump()

    def analyze_sales_performance(self) -> Dict[str, Any]:
        return self.orchestrator.pipeline.analyze_pipeline().model_dump()

    def get_recommendations(self) -> List[Dict[str, Any]]:
        return [r.model_dump() for r in self.orchestrator.recommendations.get_recommendations()]

    def get_analytics_traces(self, metric_id: str) -> List[Dict[str, Any]]:
        return [self.orchestrator.trace.generate_trace(metric_id).model_dump()]

    def detect_anomalies(self) -> List[Dict[str, Any]]:
        return [a.model_dump() for a in self.orchestrator.anomalies.detect_anomalies()]

    def get_executive_summary(self) -> Dict[str, Any]:
        return self.orchestrator.generate_executive_summary().model_dump()
