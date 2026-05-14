import asyncio
import json
import websockets
import requests
import time

def test_business_api():
    base_url = "http://localhost:8000"
    
    print("\n--- Testing Business AI API Endpoints ---")
    
    # 1. CRM Pipeline
    print("Testing CRM Pipeline...")
    res = requests.get(f"{base_url}/crm/pipeline/analyze")
    assert res.status_code == 200
    print("✔ CRM Pipeline OK")

    # 2. Marketing Analytics
    print("Testing Marketing Analytics...")
    res = requests.get(f"{base_url}/marketing/campaign/analyze?campaign_id=CAMP_123")
    assert res.status_code == 200
    print("✔ Marketing Analytics OK")

    # 3. Analytics KPI
    print("Testing Analytics KPI...")
    res = requests.get(f"{base_url}/analytics/kpi/dashboard")
    assert res.status_code == 200
    print("✔ Analytics KPI OK")

    # 4. Real-time Dashboard
    print("Testing Real-time Business Dashboard...")
    res = requests.get(f"{base_url}/business/realtime/dashboard")
    assert res.status_code == 200
    print("✔ Real-time Dashboard OK")

async def test_business_websocket():
    uri = "ws://localhost:8000/business/realtime/ws/TEST_SESSION_28_9"
    print("\n--- Testing Business AI WebSocket ---")
    
    try:
        async with websockets.connect(uri) as websocket:
            print("Connected to Business WebSocket")
            
            # Trigger a business event to broadcast
            print("Triggering business event...")
            event_payload = {
                "event_type": "KPI_UPDATE",
                "payload": {"revenue": 1500000, "conversion_rate": 28.5}
            }
            requests.post("http://localhost:8000/business/realtime/process-event", 
                          params={"event_type": "KPI_UPDATE"},
                          json=event_payload["payload"])
            
            # Wait for broadcast
            for _ in range(5):
                response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                data = json.loads(response)
                print(f"Received: {data['type']} ({data.get('event_type')})")
                if data['type'] == 'BUSINESS_REALTIME_UPDATE' and data.get('event_type') == 'KPI_UPDATE':
                    print("✔ WebSocket KPI Update received")
                    return
            
            print("✘ KPI Update not received in time")
    except Exception as e:
        print(f"✘ WebSocket Test Failed: {e}")

if __name__ == "__main__":
    try:
        test_business_api()
        asyncio.run(test_business_websocket())
        print("\nPhase 28.9 Backend Validation Complete")
    except Exception as e:
        print(f"\nValidation Failed: {e}")
