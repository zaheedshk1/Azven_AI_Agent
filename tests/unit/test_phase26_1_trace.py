import pytest
from src.vendor_ai.services.vendor_semantic_service import vendor_semantic_service

def test_trace_generation():
    raw_data = {"name": "Test Vendor", "tags": ["fabricator"]}
    result = vendor_semantic_service.analyze_vendor_profile(raw_data)
    
    trace = result["trace"]
    assert "id" in trace
    assert trace["action"] == "VENDOR_CLASSIFICATION"
    assert len(trace["logic_chain"]) > 0
    assert trace["confidence"] > 0.5
