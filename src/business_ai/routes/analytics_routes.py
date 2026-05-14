from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from src.business_ai.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Business Analytics & Conversion Intelligence"])
service = AnalyticsService()

@router.get("/conversion/analyze")
async def analyze_conversion():
    """Analyzes lead-to-client conversion rates and patterns."""
    try:
        return service.analyze_conversion()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/revenue/forecast")
async def forecast_revenue(period: str):
    """Generates revenue forecasts and trend analysis for a given period."""
    try:
        return service.forecast_revenue(period)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/campaign/roi")
async def calculate_roi(campaign_id: str):
    """Calculates ROI and effectiveness for a specific marketing campaign."""
    try:
        return service.calculate_campaign_roi(campaign_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/funnel/analyze")
async def analyze_funnel():
    """Identifies bottlenecks and leakage points in the sales funnel."""
    try:
        return service.analyze_funnel()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/business/health")
async def get_business_health():
    """Calculates and returns holistic business health scores."""
    try:
        return service.get_business_health()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/growth/predict")
async def predict_growth():
    """Predicts business growth velocity and scaling requirements."""
    try:
        return service.predict_growth()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/kpi/dashboard")
async def get_kpi_dashboard():
    """Returns a dashboard-ready summary of core business KPIs."""
    try:
        return service.get_kpi_dashboard()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sales/performance")
async def analyze_sales_performance():
    """Analyzes pipeline health and overall sales performance."""
    try:
        return service.analyze_sales_performance()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recommendations")
async def get_recommendations():
    """Generates strategic recommendations for business and conversion optimization."""
    try:
        return service.get_recommendations()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/traces")
async def get_traces(metric_id: str):
    """Retrieves explainable AI traces for specific analytics metrics."""
    try:
        return service.get_analytics_traces(metric_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/anomalies/detect")
async def detect_anomalies():
    """Detects and alerts on anomalies in sales or marketing performance."""
    try:
        return service.detect_anomalies()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/executive/summary")
async def get_executive_summary():
    """Generates a high-level executive analytics summary."""
    try:
        return service.get_executive_summary()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
