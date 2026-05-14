from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any
from src.vendor_ai.services.procurement_recommendation_service import ProcurementRecommendationService
from src.vendor_ai.orchestration.procurement_orchestrator import ProcurementOrchestrator

router = APIRouter(prefix="/vendor/recommend", tags=["Vendor Recommendation"])

service = ProcurementRecommendationService()
orchestrator = ProcurementOrchestrator()

@router.post("/products")
async def recommend_products(request: Dict[str, Any]):
    return service.get_product_recommendations(request.get("context", {}), request.get("catalog", []))

@router.post("/materials")
async def recommend_materials(context: Dict[str, Any]):
    return service.get_material_recommendations(context)

@router.post("/vendors")
async def recommend_vendors(request: Dict[str, Any]):
    return service.get_vendor_recommendations(request.get("context", {}), request.get("vendors", []))

@router.post("/brands")
async def recommend_brands(context: Dict[str, Any]):
    return service.get_brand_recommendations(context)

@router.post("/substitutions")
async def suggest_substitutions(request: Dict[str, Any]):
    return service.suggest_substitutions(request.get("product", {}), request.get("goal", "COST_OPTIMIZATION"))

@router.post("/compatibility")
async def analyze_compatibility(request: Dict[str, Any]):
    return service.analyze_compatibility(request.get("product_a", {}), request.get("product_b", {}))

@router.post("/score")
async def calculate_score(request: Dict[str, Any]):
    return service.calculate_score(request.get("product", {}), request.get("context", {}))

@router.post("/orchestrate")
async def orchestrate_procurement(request: Dict[str, Any]):
    return orchestrator.generate_procurement_strategy(request.get("context", {}), request.get("catalogs", {}))
