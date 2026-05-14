import json
import requests
from typing import Dict, Any

def test_business_analytics():
    print("\n" + "="*60)
    print("PHASE 28.6: BUSINESS ANALYTICS & CONVERSION VALIDATION")
    print("="*60)

    base_url = "http://localhost:8000/analytics"
    
    # 1. Test Conversion Analysis
    print("\n1. Testing Conversion Analysis...")
    try:
        response = requests.get(f"{base_url}/conversion/analyze")
        res = response.json()
        print(f"✅ Lead-to-Client Rate: {res['lead_to_client_rate']}")
        print(f"   Top Channels: {res['high_performing_channels']}")
    except Exception as e:
        print(f"❌ Conversion Analysis Failed: {e}")

    # 2. Test Revenue Forecast
    print("\n2. Testing Revenue Forecast...")
    try:
        response = requests.get(f"{base_url}/revenue/forecast?period=Q3-2026")
        res = response.json()
        print(f"✅ Forecasted Revenue: {res['projected_revenue']}")
        print(f"   Growth Rate: {res['growth_rate']}")
    except Exception as e:
        print(f"❌ Revenue Forecast Failed: {e}")

    # 3. Test Campaign ROI
    print("\n3. Testing Campaign ROI...")
    try:
        response = requests.get(f"{base_url}/campaign/roi?campaign_id=CAMP_789")
        res = response.json()
        print(f"✅ ROI Multiple: {res['roi_multiple']}")
        print(f"   Revenue Generated: {res['revenue_generated']}")
    except Exception as e:
        print(f"❌ Campaign ROI Failed: {e}")

    # 4. Test Funnel Analysis
    print("\n4. Testing Funnel Analysis...")
    try:
        response = requests.get(f"{base_url}/funnel/analyze")
        res = response.json()
        print(f"✅ Bottlenecks Detected: {res['bottleneck_stages']}")
        print(f"   Leakage Points: {len(res['leakage_points'])}")
    except Exception as e:
        print(f"❌ Funnel Analysis Failed: {e}")

    # 5. Test Business Health
    print("\n5. Testing Business Health...")
    try:
        response = requests.get(f"{base_url}/business/health")
        res = response.json()
        print(f"✅ Overall Health Score: {res['overall_score']}")
        print(f"   Status: {res['status']}")
    except Exception as e:
        print(f"❌ Business Health Failed: {e}")

    # 6. Test Growth Prediction
    print("\n6. Testing Growth Prediction...")
    try:
        response = requests.get(f"{base_url}/growth/predict")
        res = response.json()
        print(f"✅ Scaling Potential: {res['scaling_potential']}")
        print(f"   Capacity Risk Score: {res['capacity_risk_score']}")
    except Exception as e:
        print(f"❌ Growth Prediction Failed: {e}")

    # 7. Test KPI Dashboard
    print("\n7. Testing KPI Dashboard...")
    try:
        response = requests.get(f"{base_url}/kpi/dashboard")
        res = response.json()
        print(f"✅ Avg Deal Size: {res['avg_deal_size']}")
        print(f"   Sales Velocity: {res['sales_velocity']}")
    except Exception as e:
        print(f"❌ KPI Dashboard Failed: {e}")

    # 8. Test Sales Performance
    print("\n8. Testing Sales Performance...")
    try:
        response = requests.get(f"{base_url}/sales/performance")
        res = response.json()
        print(f"✅ Pipeline Value: {res['total_pipeline_value']}")
        print(f"   Health Score: {res['health_score']}")
    except Exception as e:
        print(f"❌ Sales Performance Failed: {e}")

    # 9. Test Recommendations
    print("\n9. Testing Recommendations...")
    try:
        response = requests.get(f"{base_url}/recommendations")
        res = response.json()
        print(f"✅ Strategic Recommendations: {len(res)}")
        for r in res:
            print(f"   - {r['target_area']}: {r['suggestion']}")
    except Exception as e:
        print(f"❌ Recommendations Failed: {e}")

    # 10. Test Anomaly Detection
    print("\n10. Testing Anomaly Detection...")
    try:
        response = requests.get(f"{base_url}/anomalies/detect")
        res = response.json()
        print(f"✅ Anomalies Found: {len(res)}")
        if res:
            print(f"   First Anomaly: {res[0]['description']}")
    except Exception as e:
        print(f"❌ Anomaly Detection Failed: {e}")

    # 11. Test Analytics Traces
    print("\n11. Testing Analytics Traces...")
    try:
        response = requests.get(f"{base_url}/traces?metric_id=CONVERSION_RATE")
        res = response.json()
        print(f"✅ Traces Retrieved: {len(res)}")
        print(f"   Logic Chain Step 1: {res[0]['logic_chain'][0]}")
    except Exception as e:
        print(f"❌ Analytics Traces Failed: {e}")

    # 12. Test Executive Summary
    print("\n12. Testing Executive Summary...")
    try:
        response = requests.get(f"{base_url}/executive/summary")
        res = response.json()
        print(f"✅ Executive Outlook: {res['growth_outlook']}")
        print(f"   Health Status: {res['health_status']}")
        print(f"   Top Metrics: {list(res['top_metrics'].keys())}")
    except Exception as e:
        print(f"❌ Executive Summary Failed: {e}")

    print("\n" + "="*60)
    print("PHASE 28.6 VALIDATION COMPLETE")
    print("="*60)

if __name__ == "__main__":
    test_business_analytics()
