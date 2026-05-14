import pytest
from src.client_ai.spatial.engine.room_sizing_engine import RoomSizingEngine

def test_sizing_logic():
    engine = RoomSizingEngine()
    
    # Large family + social
    reqs_large = engine.calculate_sizes({"family": {"total_count": 6}}, ["SOCIAL_GATHERING"])
    living = next(r for r in reqs_large if r.room_type == "LIVING_ROOM")
    assert living.recommended_area_sqm > 25.0
    
    # Small family + productivity
    reqs_small = engine.calculate_sizes({"family": {"total_count": 2}}, ["WORK_FROM_HOME"])
    office = next(r for r in reqs_small if r.room_type == "OFFICE")
    assert office.priority == "HIGH"

def test_sizing_reasoning():
    engine = RoomSizingEngine()
    reqs = engine.calculate_sizes({"family": {"total_count": 5}}, ["LUXURY"])
    living = next(r for r in reqs if r.room_type == "LIVING_ROOM")
    assert any("luxury" in r.lower() for r in living.reasoning)
