import pytest
from src.vendor_ai.services.vendor_semantic_service import vendor_semantic_service

def test_vendor_profile_analysis():
    raw_data = {
        "name": "Luxury Marble Ltd",
        "tags": ["manufacturer", "luxury", "imported"],
        "specialties": ["flooring", "cladding"],
        "brands": ["Carrara Select"],
        "location": "Italy",
        "reliability": 0.95
    }
    
    result = vendor_semantic_service.analyze_vendor_profile(raw_data)
    profile = result["profile"]
    trace = result["trace"]
    
    assert profile["type"] == "MANUFACTURER"
    assert profile["tier"] == "LUXURY"
    assert "ITALY" in profile["location"].upper()
    assert len(trace["logic_chain"]) >= 3
    assert trace["confidence"] >= 0.8
