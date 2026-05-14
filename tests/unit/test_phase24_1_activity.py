import pytest
from src.interior_ai.semantic.activity_mapper import ActivityMapper
from src.interior_ai.ontology.room_types import RoomType
from src.interior_ai.ontology.activity_types import ActivityType

def test_bedroom_activities():
    mapper = ActivityMapper()
    activities = mapper.get_activities(RoomType.BEDROOM)
    assert ActivityType.SLEEPING in activities
    assert ActivityType.STORING_CLOTHES in activities

def test_kitchen_activities():
    mapper = ActivityMapper()
    activities = mapper.get_activities(RoomType.KITCHEN)
    assert ActivityType.COOKING in activities
    assert ActivityType.WASHING_DISHES in activities

def test_living_activities():
    mapper = ActivityMapper()
    activities = mapper.get_activities(RoomType.LIVING_ROOM)
    assert ActivityType.WATCHING_TV in activities
    assert ActivityType.CONVERSING in activities
