from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from src.vendor_ai.services.vendor_semantic_service import vendor_semantic_service

router = APIRouter(prefix="/vendor", tags=["Vendor & Product AI"])

@router.post("/profile/analyze")
async def analyze_vendor_profile(raw_data: Dict[str, Any]):
    """Analyzes a vendor's profile and determines type/tier."""
    try:
        return vendor_semantic_service.analyze_vendor_profile(raw_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/product/classify")
async def classify_product(raw_data: Dict[str, Any]):
    """Classifies a product into categories and material types."""
    try:
        return vendor_semantic_service.classify_product(raw_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/material/analyze")
async def analyze_material(raw_data: Dict[str, Any]):
    """Analyzes material properties and base constituent mapping."""
    try:
        return vendor_semantic_service.analyze_material(raw_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/brand/classify")
async def classify_brand(raw_data: Dict[str, Any]):
    """Identifies brand tier and origin."""
    try:
        return vendor_semantic_service.classify_brand(raw_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/ontology/categories")
async def get_ontology_categories():
    """Returns the canonical product category taxonomy."""
    return vendor_semantic_service.get_ontology_categories()

@router.get("/semantic/trace/{subject_id}")
async def get_semantic_trace(subject_id: str):
    """Retrieves the latest semantic trace for a subject (mock for foundation phase)."""
    return {
        "subject_id": subject_id,
        "traces": []
    }
