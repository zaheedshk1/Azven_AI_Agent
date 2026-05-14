import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_emotional_analyze_api():
    payload = {
        "client_data": {
            "client_id": "client_101",
            "description": "I want a very peaceful, clean, and luxurious home with focus on health.",
            "preferences": {"lifestyle": ["Luxury"]},
            "health": {"sleep_priority": True}
        },
        "spatial_data": {
            "area": 1500,
            "rooms": ["Living", "Master", "Office"],
            "min_corridor_width": 1200,
            "has_focal_point": True
        }
    }
    response = client.post("/client/emotional/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "profile" in data
    assert "psychology_report" in data
    assert "trace" in data
    assert data["profile"]["primary_intent"]["dominant_mood"] in ["CALM", "LUXURIOUS", "MINIMAL", "WELLNESS"]

def test_emotional_comfort_api():
    spatial_data = {"area": 10, "furniture_count": 10}
    response = client.post("/client/emotional/comfort", json=spatial_data)
    assert response.status_code == 200
    assert response.json()[0]["category"] == "Visual"

def test_emotional_wellness_api():
    payload = {"description": "yoga and meditation", "health": {}}
    response = client.post("/client/emotional/wellness", json=payload)
    assert response.status_code == 200
    assert response.json()["meditation_needs"] is True
