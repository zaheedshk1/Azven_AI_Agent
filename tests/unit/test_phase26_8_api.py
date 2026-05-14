import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_api_realtime_inventory():
    payload = {
        "session_id": "test_sess",
        "item_id": "ITEM1",
        "stock_level": 2
    }
    response = client.post("/vendor/realtime/inventory", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUCCESS"
    assert any(r["type"] == "ALERT" for r in data["reactions"])

def test_api_realtime_pricing():
    payload = {
        "session_id": "test_sess",
        "item_id": "ITEM1",
        "old_price": 500,
        "new_price": 650
    }
    response = client.post("/vendor/realtime/pricing", json=payload)
    assert response.status_code == 200
    data = response.json()
    # Fluctuation is 30%, should trigger alert
    assert any(r["type"] == "ALERT" for r in data["reactions"])

def test_api_realtime_event():
    payload = {
        "session_id": "test_sess",
        "type": "INVENTORY_CHANGE",
        "payload": {"item_id": "I1", "stock_level": 0}
    }
    response = client.post("/vendor/realtime/event", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["event_id"].startswith("EVT_")
    assert any(r["type"] == "ADAPTATION" for r in data["reactions"])
