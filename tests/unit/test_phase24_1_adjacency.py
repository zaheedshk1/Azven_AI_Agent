import pytest
from src.interior_ai.ontology.adjacency_rules import InteriorAdjacencyRules
from src.interior_ai.ontology.room_types import RoomType

def test_recommended_adjacencies():
    assert InteriorAdjacencyRules.get_status(RoomType.KITCHEN, RoomType.DINING_ROOM) == "RECOMMENDED"
    assert InteriorAdjacencyRules.get_status(RoomType.BEDROOM, RoomType.TOILET) == "RECOMMENDED"

def test_discouraged_adjacencies():
    assert InteriorAdjacencyRules.get_status(RoomType.TOILET, RoomType.DINING_ROOM) == "DISCOURAGED"
    assert InteriorAdjacencyRules.get_status(RoomType.TOILET, RoomType.KITCHEN) == "DISCOURAGED"

def test_neutral_adjacencies():
    assert InteriorAdjacencyRules.get_status(RoomType.BEDROOM, RoomType.BALCONY) == "NEUTRAL"
