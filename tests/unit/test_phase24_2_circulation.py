import pytest
from src.interior_ai.furniture.circulation_engine import CirculationEngine
from src.interior_ai.models.furniture_models import FurnitureItem
from src.interior_ai.furniture.furniture_dimensions import FurnitureDimension
from shapely.geometry import box

def test_usable_area_calculation():
    engine = CirculationEngine()
    room_poly = box(0, 0, 5000, 5000)
    items = [
        FurnitureItem(
            item_id="F1",
            type="KING_BED",
            category="BEDROOM",
            position=[2500, 2500, 0],
            dimensions=FurnitureDimension(width=2000, depth=2000, height=500)
        )
    ]
    usable_area = engine.calculate_usable_area(room_poly, items)
    assert usable_area.area == (5000*5000) - (2000*2000)

def test_circulation_bottlenecks():
    engine = CirculationEngine()
    room_poly = box(0, 0, 2000, 5000)
    # Put two items that leave only a narrow gap
    items = [
        FurnitureItem(
            item_id="F1",
            type="BOX",
            category="G",
            position=[400, 2500, 0],
            dimensions=FurnitureDimension(width=800, depth=1000, height=500)
        ),
        FurnitureItem(
            item_id="F2",
            type="BOX",
            category="G",
            position=[1600, 2500, 0],
            dimensions=FurnitureDimension(width=800, depth=1000, height=500)
        )
    ]
    # Gap is from x=800 to x=1200 -> 400mm width
    bottlenecks = engine.get_circulation_bottlenecks(room_poly, items, min_width=500)
    assert len(bottlenecks) > 0
    assert bottlenecks[0]["type"] == "NARROW_PASSAGE"
