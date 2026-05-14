import pytest
from src.vendor_ai.recommendation.material_recommender import MaterialRecommender

def test_material_recommendation():
    recommender = MaterialRecommender()
    context = {
        "style": "ITALIAN",
        "budget_tier": "LUXURY",
        "room_type": "KITCHEN",
        "special_requirements": ["MOISTURE"]
    }
    
    result = recommender.recommend_materials(context)
    
    assert "recommended_materials" in result
    material_names = [m["name"] for m in result["recommended_materials"]]
    assert "Quartz" in material_names
    assert "Statuario Marble" in material_names
    assert "HDHMR" in material_names
    assert "trace" in result
