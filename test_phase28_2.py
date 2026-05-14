import requests
import json

BASE_URL = "http://localhost:8000/marketing"

def test_marketing_intelligence_flow():
    print("Starting Phase 28.2 Marketing Intelligence Tests...")
    
    # 1. Campaign Generation
    print("\n1. Testing Campaign Generation...")
    payload = {
        "name": "Emerald Heights Launch",
        "type": "BRANDING",
        "channel": "INSTAGRAM",
        "target_tier": "LUXURY",
        "budget": 75000,
        "category": "RESIDENTIAL_VILLA"
    }
    res = requests.post(f"{BASE_URL}/campaign/generate", json=payload)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"Campaign: {data['campaign']['name']}")
        print(f"Base Post Headline: {data['base_post']['headline']}")
        print(f"Adapted Variant (LinkedIn): {data['adapted_variant']['adapted_headline']}")
        print(f"Engagement Forecast: {data['forecast']['estimated_reach']} reach")
        print(f"Trace involved platforms: {data['trace']['involved_platforms']}")

    # 2. Caption Generation
    print("\n2. Testing Caption Generation...")
    res = requests.get(f"{BASE_URL}/caption/generate", params={"tone": "LUXURY"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Hook: {res.json()['hook']}")

    # 3. Hashtag Optimization
    print("\n3. Testing Hashtag Optimization...")
    res = requests.get(f"{BASE_URL}/hashtags/optimize", params={"platform": "INSTAGRAM", "category": "RESIDENTIAL_VILLA"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Top Hashtag: {res.json()[0]['tag']}")

    # 4. Audience Analysis
    print("\n4. Testing Audience Analysis...")
    res = requests.get(f"{BASE_URL}/audience/analyze", params={"tier": "LUXURY"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Segment: {res.json()['segment_name']}")
        print(f"Conversion Prob: {res.json()['conversion_probability']}")

    # 5. Content Scheduling
    print("\n5. Testing Content Scheduling...")
    res = requests.get(f"{BASE_URL}/content/schedule", params={"campaign_id": "CAMP_01"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Instagram Window: {res.json()['best_posting_windows']['INSTAGRAM']}")

    # 6. Campaign Analytics
    print("\n6. Testing Campaign Analytics...")
    res = requests.get(f"{BASE_URL}/campaign/analyze", params={"campaign_id": "CAMP_01"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"ROI: {data['analytics']['roi']}")
        print(f"Performance Score: {data['performance_score']['overall_score']}")

    # 7. Recommendations
    print("\n7. Testing Recommendations...")
    res = requests.get(f"{BASE_URL}/recommendations", params={"campaign_id": "CAMP_01"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Recs: {res.json()[0]}")

    print("\nPhase 28.2 Marketing Intelligence Tests Complete.")

if __name__ == "__main__":
    test_marketing_intelligence_flow()
