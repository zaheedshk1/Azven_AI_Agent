import pytest
from src.interior_ai.furniture.layout_optimizer import LayoutOptimizer
from src.interior_ai.models.furniture_models import FurnitureItem
from src.interior_ai.furniture.furniture_dimensions import FurnitureDimension
from shapely.geometry import box

def test_layout_optimization_suggestion():
    optimizer = LayoutOptimizer()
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
    suggestions = optimizer.suggest_improvements(items, room_poly)
    assert len(suggestions) > 0
    assert suggestions[0].item_id == "F1"
    assert suggestions[0].suggested_position == [2500, 2500, 0] # center of room
