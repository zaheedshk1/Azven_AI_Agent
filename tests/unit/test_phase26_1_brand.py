import pytest
from src.vendor_ai.services.vendor_semantic_service import vendor_semantic_service

def test_brand_classification():
    raw_data = {
        "name": "Hacker Kitchens",
        "categories": ["Modular Kitchen"]
    }
    
    result = vendor_semantic_service.classify_brand(raw_data)
    brand = result["brand"]
    
    assert brand["tier"] == "LUXURY"
    assert "Hacker" in brand["name"]

def test_budget_brand():
    raw_data = {"name": "Cera Sanitaryware"}
    result = vendor_semantic_service.classify_brand(raw_data)
    assert result["brand"]["tier"] == "BUDGET"
