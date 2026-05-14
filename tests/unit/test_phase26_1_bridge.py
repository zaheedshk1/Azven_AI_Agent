import pytest
from src.vendor_ai.coordination.vendor_context_bridge import vendor_context_bridge

def test_vendor_context_bridge():
    items = [
        {"id": "item1", "name": "Marble Flooring", "brand": "Hacker"},
        {"id": "item2", "name": "Plywood Board", "tags": ["budget"]}
    ]
    
    context = vendor_context_bridge.get_procurement_context(items)
    
    assert len(context["processed_items"]) == 2
    assert "Hacker" in context["brand_landscape"]
    assert context["brand_landscape"]["Hacker"]["tier"] == "LUXURY"
    assert context["logistics_summary"]["avg_lead_time"] >= 7
