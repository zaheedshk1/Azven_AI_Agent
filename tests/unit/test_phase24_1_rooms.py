import pytest
from src.interior_ai.semantic.room_classifier import RoomClassifier
from src.interior_ai.ontology.room_types import RoomType

def test_bedroom_classification():
    classifier = RoomClassifier()
    room_geo = {
        "id": "R1",
        "area": 12.0,
        "bounds": [0, 0, 4000, 3000],
        "is_closed": True
    }
    topology = []
    
    result = classifier.classify_room("R1", room_geo, topology)
    assert result.predicted_type == RoomType.BEDROOM
    assert result.confidence >= 0.3

def test_master_bedroom_classification():
    classifier = RoomClassifier()
    room_geo = {
        "id": "R2",
        "area": 22.0,
        "bounds": [0, 0, 5000, 4400],
        "is_closed": True
    }
    topology = []
    
    result = classifier.classify_room("R2", room_geo, topology)
    assert result.predicted_type == RoomType.MASTER_BEDROOM

def test_corridor_classification():
    classifier = RoomClassifier()
    room_geo = {
        "id": "R3",
        "area": 10.0,
        "bounds": [0, 0, 1000, 10000],
        "is_closed": True
    }
    topology = []
    
    result = classifier.classify_room("R3", room_geo, topology)
    assert result.predicted_type == RoomType.CORRIDOR

def test_toilet_classification():
    classifier = RoomClassifier()
    room_geo = {
        "id": "R4",
        "area": 4.5,
        "bounds": [0, 0, 2000, 2250],
        "is_closed": True
    }
    topology = []
    
    result = classifier.classify_room("R4", room_geo, topology)
    assert result.predicted_type == RoomType.TOILET
