import pytest
from src.interior_ai.boq.boq_orchestrator import BOQOrchestrator
from src.interior_ai.models.boq_models import BudgetTier

def test_full_boq_generation():
    orchestrator = BOQOrchestrator()
    rooms_data = [
        {
            "id": "BED_01",
            "room_type": "BEDROOM",
            "area_sqft": 150.0,
            "perimeter_ft": 50.0,
            "furniture": [
                {"type": "WARDROBE", "dimensions": {"width": 1828.8, "height": 2133.6, "depth": 609.6}},
                {"type": "BED", "dimensions": {"width": 1828.8, "height": 1981.2, "depth": 457.2}}
            ]
        }
    ]
    
    boq = orchestrator.generate_full_boq("PROJ_7", rooms_data, BudgetTier.PREMIUM)
    
    assert boq.project_id == "PROJ_7"
    assert len(boq.rooms) == 1
    assert boq.grand_total > 0
    assert "FURNITURE" in boq.category_totals
    assert "CEILING" in boq.category_totals
    assert boq.budget_tier == BudgetTier.PREMIUM
