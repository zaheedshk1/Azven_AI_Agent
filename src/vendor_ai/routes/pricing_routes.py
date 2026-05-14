from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.vendor_ai.services.procurement_pricing_service import ProcurementPricingService
from src.vendor_ai.orchestration.pricing_orchestrator import PricingOrchestrator

router = APIRouter(prefix="/vendor/pricing", tags=["Vendor Pricing"])

service = ProcurementPricingService()
orchestrator = PricingOrchestrator()

@router.post("/analyze")
async def analyze_pricing(request: Dict[str, Any]):
    return service.analyze_pricing(request.get("product", {}), request.get("context", {}))

@router.post("/forecast")
async def forecast_pricing(request: Dict[str, Any]):
    return service.get_forecast(request.get("total", 0), request.get("months", 12))

@router.post("/compare")
async def compare_vendors(request: Dict[str, Any]):
    return service.compare(request.get("item_id", ""), request.get("vendors", []))

@router.post("/optimize")
async def optimize_budget(request: Dict[str, Any]):
    return service.optimize(request.get("items", []), request.get("target_saving", 0))

@router.post("/fluctuation")
async def track_fluctuation(request: Dict[str, Any]):
    return service.track_fluctuation(request.get("category", ""))

@router.post("/affordability")
async def check_affordability(request: Dict[str, Any]):
    return service.check_affordability(request.get("selections", []), request.get("budget", 0))

@router.post("/phasing")
async def plan_phases(request: Dict[str, Any]):
    return service.plan_phases(request.get("items", []), request.get("budget", 0))

@router.post("/orchestrate")
async def orchestrate_pricing(request: Dict[str, Any]):
    return orchestrator.generate_procurement_strategy(request.get("selections", []), request.get("context", {}))
