import pytest
from src.interior_ai.boq.boq_engine import BOQEngine
from src.interior_ai.models.boq_models import BudgetTier

def test_generate_project_boq():
    engine = BOQEngine()
    rooms_data = [
        {
            "room_id": "LIVING_01",
            "room_type": "LIVING_ROOM",
            "area_sqft": 200.0,
            "perimeter_ft": 60.0,
            "furniture": [
                {"type": "WARDROBE", "category": "STORAGE", "dimensions": {"width": 6.0, "height": 7.0}}
            ]
        }
    ]
    
    boq = engine.generate_project_boq("PROJ_001", rooms_data, BudgetTier.MID_RANGE)
    
    assert boq.project_id == "PROJ_001"
    assert len(boq.rooms) == 1
    assert boq.grand_total > 0
    assert boq.total_material_cost > 0
    assert boq.contingency_amount > 0
    assert boq.budget_tier == BudgetTier.MID_RANGE
