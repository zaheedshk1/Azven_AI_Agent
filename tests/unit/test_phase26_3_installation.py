import pytest
from src.vendor_ai.compatibility.installation_dependency_engine import InstallationDependencyEngine

def test_installation_dependencies():
    engine = InstallationDependencyEngine()
    
    products = [
        {"category": "FLOORING"},
        {"category": "FURNITURE"},
        {"category": "CEILING"},
        {"category": "LIGHTING"}
    ]
    
    result = engine.check_installation_dependencies(products)
    
    assert "FLOORING -> FURNITURE" in result["suggested_sequence"]
    assert "CEILING -> LIGHTING" in result["suggested_sequence"]
    assert any("completed before furniture" in l for l in result["logic"])
