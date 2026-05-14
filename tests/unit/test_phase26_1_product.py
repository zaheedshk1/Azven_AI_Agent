import pytest
from src.vendor_ai.services.vendor_semantic_service import vendor_semantic_service

def test_product_classification():
    raw_data = {
        "name": "High-Gloss Vitrified Tile",
        "tags": ["premium", "flooring"],
        "lead_time": 14,
        "warranty": 5,
        "specifications": {"size": "600x600"}
    }
    
    result = vendor_semantic_service.classify_product(raw_data)
    product = result["product"]
    
    assert product["analysis"]["category"] == "FLOORING"
    assert product["analysis"]["pricing_tier"] == "PREMIUM"
    assert product["analysis"]["lead_time_days"] == 14
    assert product["analysis"]["warranty_years"] == 5.0
