import pytest
from src.interior_ai.models.interior_models import InteriorRoomState, FurnitureLayout, InteriorElement
from src.interior_ai.ontology.room_types import RoomType
from src.interior_ai.ontology.style_types import InteriorStyle

def create_mock_room_state(room_id: str = "ROOM_1", area: float = 20.0, materials: list = None) -> InteriorRoomState:
    return InteriorRoomState(
        room_id=room_id,
        room_type=RoomType.BEDROOM,
        functions=[],
        activities=[],
        layout=FurnitureLayout(
            room_id=room_id,
            items=[
                InteriorElement(
                    element_id="BED_1",
                    element_type="FURNITURE",
                    category="BED",
                    geometry={"width": 1800, "length": 2000},
                    metadata={"style": InteriorStyle.MODERN, "area_sqm": 3.6}
                )
            ],
            style=InteriorStyle.MODERN
        ),
        is_private=True,
        area_sqm=area,
        proportions={"length": 5.0, "width": 4.0, "ratio": 1.25},
        adjacencies=[],
        metadata={
            "materials": materials or ["PLYWOOD", "PAINT"],
            "lighting": {"has_ambient": True},
            "min_path_width_mm": 1000,
            "colors": ["WHITE", "GREY"]
        }
    )
