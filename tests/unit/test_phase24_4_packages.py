import pytest
from src.interior_ai.boq.package_generator import PackageGenerator
from src.interior_ai.models.boq_models import BudgetTier

def test_package_generation():
    gen = PackageGenerator()
    pkg = gen.generate_room_package("LIVING_ROOM", BudgetTier.LUXURY)
    assert pkg["room_type"] == "LIVING_ROOM"
    assert "Italian Leather Sofa" in pkg["package_details"]["items"]
    assert "-" in pkg["package_details"]["estimated_range"]
