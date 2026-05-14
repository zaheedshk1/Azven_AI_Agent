import pytest
from src.vendor_ai.recommendation.product_recommender import ProductRecommender

def test_product_recommendation():
    recommender = ProductRecommender()
    context = {
        "style": "MODERN_LUXURY",
        "budget_tier": "LUXURY"
    }
    catalog = [
        {
            "id": "PROD_1",
            "name": "Luxury Veneer Wardrobe",
            "styles": ["MODERN_LUXURY"],
            "pricing_tier": "LUXURY",
            "durability_rating": 0.9,
            "maintenance_difficulty": 0.2,
            "sustainability_score": 0.8
        },
        {
            "id": "PROD_2",
            "name": "Economy Laminate Wardrobe",
            "styles": ["MINIMALIST"],
            "pricing_tier": "ECONOMY",
            "durability_rating": 0.6,
            "maintenance_difficulty": 0.1,
            "sustainability_score": 0.4
        }
    ]
    
    result = recommender.recommend_products(context, catalog)
    
    assert "recommendations" in result
    assert len(result["recommendations"]) > 0
    assert result["recommendations"][0]["product"]["id"] == "PROD_1"
    assert result["recommendations"][0]["score"] > 0.8
    assert "trace" in result
