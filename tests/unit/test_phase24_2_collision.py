import pytest
from src.interior_ai.furniture.furniture_validator import FurnitureValidator
from src.interior_ai.models.furniture_models import FurnitureItem
from src.interior_ai.furniture.furniture_dimensions import FurnitureDimension
from shapely.geometry import box

def test_layout_validation_collision():
    validator = FurnitureValidator()
    room_poly = box(0, 0, 5000, 5000)
    items = [
        FurnitureItem(
            item_id="F1",
            type="QUEEN_BED",
            category="BEDROOM",
            position=[2500, 2500, 0],
            dimensions=FurnitureDimension(width=2000, depth=2000, height=500)
        ),
        FurnitureItem(
            item_id="F2",
            type="SIDE_TABLE",
            category="BEDROOM",
            position=[2600, 2500, 0], # Overlapping F1
            dimensions=FurnitureDimension(width=500, depth=500, height=500)
        )
    ]
    report = validator.validate_layout("TEST", items, room_poly)
    assert any(v.violation_type == "FURNITURE_COLLISION" for v in report.violations)

def test_layout_validation_boundary():
    validator = FurnitureValidator()
    room_poly = box(0, 0, 5000, 5000)
    items = [
        FurnitureItem(
            item_id="F1",
            type="QUEEN_BED",
            category="BEDROOM",
            position=[5500, 2500, 0], # Outside
            dimensions=FurnitureDimension(width=2000, depth=2000, height=500)
        )
    ]
    report = validator.validate_layout("TEST", items, room_poly)
    assert any(v.violation_type == "BOUNDARY_COLLISION" for v in report.violations)
