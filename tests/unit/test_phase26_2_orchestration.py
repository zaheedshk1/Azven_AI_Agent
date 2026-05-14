import pytest
from src.vendor_ai.orchestration.procurement_orchestrator import ProcurementOrchestrator

def test_procurement_orchestration():
    orchestrator = ProcurementOrchestrator()
    
    context = {
        "style": "MODERN_LUXURY",
        "budget_tier": "LUXURY",
        "room_type": "KITCHEN"
    }
    
    catalogs = {
        "products": [
            {
                "id": "PROD_1",
                "name": "Luxury Veneer Wardrobe",
                "styles": ["MODERN_LUXURY"],
                "pricing_tier": "LUXURY",
                "durability_rating": 0.9,
                "maintenance_difficulty": 0.2,
                "sustainability_score": 0.8
            }
        ],
        "vendors": [
            {
                "id": "VEND_1",
                "name": "Luxury Furniture Hub",
                "tier": "LUXURY",
                "location": "Mumbai",
                "reliability_score": 0.95
            }
        ]
    }
    
    result = orchestrator.generate_procurement_strategy(context, catalogs)
    
    assert result["status"] == "SUCCESS"
    assert "materials" in result
    assert "products" in result
    assert "vendors" in result
    assert "orchestration_trace" in result
    assert len(result["orchestration_trace"].logic_chain) > 3
