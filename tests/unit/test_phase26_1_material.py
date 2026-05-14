import pytest
from src.vendor_ai.services.vendor_semantic_service import vendor_semantic_service

def test_material_analysis():
    raw_data = {
        "name": "Teak Wood Veneer",
        "finishes": ["Matt", "Satin", "High Gloss"],
        "properties": {"resistance": "termite"}
    }
    
    result = vendor_semantic_service.analyze_material(raw_data)
    material = result["material"]
    
    assert material["category"] == "SURFACE_FINISHES"
    assert material["base_material"] == "VENEER"
    assert len(material["finish_options"]) == 3
