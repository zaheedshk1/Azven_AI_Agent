import pytest
from src.client_ai.spatial.engine.activity_room_mapper import ActivityRoomMapper

def test_activity_mapping():
    mapper = ActivityRoomMapper()
    activities = ["COOKING_INTENSIVE", "REMOTE_WORK"]
    rooms = mapper.map_activities_to_rooms(activities)
    
    assert "KITCHEN" in rooms
    assert "PANTRY" in rooms
    assert "OFFICE" in rooms
    assert len(rooms) >= 4

def test_unknown_activity():
    mapper = ActivityRoomMapper()
    rooms = mapper.map_activities_to_rooms(["UNKNOWN_ACTIVITY"])
    assert rooms == []
