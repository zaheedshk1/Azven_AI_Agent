from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.vendor_ai.services.compatibility_service import CompatibilityService
from src.vendor_ai.orchestration.compatibility_orchestrator import CompatibilityOrchestrator

router = APIRouter(prefix="/vendor/compatibility", tags=["Vendor Compatibility"])

service = CompatibilityService()
orchestrator = CompatibilityOrchestrator()

@router.post("/materials")
async def check_materials(request: Dict[str, Any]):
    return service.check_materials(request.get("mat_a", {}), request.get("mat_b", {}))

@router.post("/finishes")
async def check_finishes(request: Dict[str, Any]):
    return service.check_finishes(request.get("fin_a", {}), request.get("fin_b", {}))

@router.post("/structural")
async def check_structural(request: Dict[str, Any]):
    return service.check_structural(request.get("product", {}), request.get("context", {}))

@router.post("/environment")
async def check_environmental(request: Dict[str, Any]):
    return service.check_environmental(request.get("product", {}), request.get("environment", {}))

@router.post("/brands")
async def check_brands(request: Dict[str, Any]):
    return service.check_brands(request.get("brand_a", {}), request.get("brand_b", {}))

@router.post("/functional")
async def check_functional(request: Dict[str, Any]):
    return service.check_functional(request.get("prod_a", {}), request.get("prod_b", {}))

@router.post("/installations")
async def check_installations(request: Dict[str, Any]):
    return service.check_installations(request.get("products", []))

@router.post("/emotional")
async def check_emotional_harmony(request: Dict[str, Any]):
    return service.check_emotional_harmony(request.get("products", []), request.get("mood", "Cozy"))

@router.post("/conflicts")
async def check_conflicts(request: Dict[str, Any]):
    return service.check_conflicts(request.get("products", []), request.get("context", {}))

@router.post("/orchestrate")
async def orchestrate_compatibility(request: Dict[str, Any]):
    return orchestrator.orchestrate_compatibility(request.get("products", []), request.get("context", {}))
