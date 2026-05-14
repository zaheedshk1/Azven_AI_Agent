import json
import requests
from typing import Dict, Any

def test_proposal_intelligence():
    print("\n" + "="*60)
    print("PHASE 28.4: PROPOSAL & QUOTATION INTELLIGENCE VALIDATION")
    print("="*60)

    base_url = "http://localhost:8000/proposal"
    
    # 1. Test Proposal Generation
    print("\n1. Testing Proposal Generation...")
    proposal_request = {
        "lead_id": "LEAD_789",
        "project_id": "PROJ_101",
        "category": "RESIDENTIAL_VILLA",
        "tier": "LUXURY",
        "boq_data": [
            {"category": "Flooring", "material": 500000, "labor": 100000, "markup": 50000, "count": 1},
            {"category": "Kitchen", "material": 800000, "labor": 150000, "markup": 80000, "count": 1}
        ]
    }
    
    try:
        response = requests.post(f"{base_url}/generate", json=proposal_request)
        proposal = response.json()
        print(f"✅ Proposal Generated: {proposal['id']}")
        print(f"   Status: {proposal['status']}")
        print(f"   Sections Count: {len(proposal['sections'])}")
        print(f"   Total Price: {proposal['quotation']['total_final']}")
        proposal_v1 = proposal # Save for comparison
    except Exception as e:
        print(f"❌ Proposal Generation Failed: {e}")

    # 2. Test Quotation Analysis
    print("\n2. Testing Quotation Analysis...")
    boq_raw = [
        {"category": "Lighting", "material": 200000, "labor": 30000, "markup": 20000, "count": 10}
    ]
    try:
        response = requests.post(f"{base_url}/quotation/create", json=boq_raw)
        quotation = response.json()
        print(f"✅ Quotation Created. Subtotal: {quotation['subtotal']}")
        print(f"   Categories: {[s['category'] for s in quotation['summaries']]}")
    except Exception as e:
        print(f"❌ Quotation Analysis Failed: {e}")

    # 3. Test Pricing Narrative
    print("\n3. Testing Pricing Narrative...")
    try:
        response = requests.get(f"{base_url}/pricing/narrative?tier=LUXURY&complexity=HIGH")
        narrative = response.json()
        print(f"✅ Narrative Generated: {narrative['premium_impact_explanation']}")
    except Exception as e:
        print(f"❌ Pricing Narrative Failed: {e}")

    # 4. Test Milestone Generation
    print("\n4. Testing Milestone Generation...")
    try:
        response = requests.get(f"{base_url}/milestones/generate?total_amount=1000000")
        milestones = response.json()
        print(f"✅ Milestones Generated: {len(milestones)} milestones")
        for m in milestones:
            print(f"   - {m['name']}: {m['amount']} ({m['percentage']}%)")
    except Exception as e:
        print(f"❌ Milestone Generation Failed: {e}")

    # 5. Test Contract Summary
    print("\n5. Testing Contract Summary...")
    try:
        response = requests.get(f"{base_url}/contracts/summarize")
        summary = response.json()
        print(f"✅ Contract Summary: {len(summary['inclusions'])} inclusions, {len(summary['exclusions'])} exclusions")
    except Exception as e:
        print(f"❌ Contract Summary Failed: {e}")

    # 6. Test Client Adaptation
    print("\n6. Testing Client Adaptation...")
    try:
        adapt_request = {"proposal_id": "PROP_TEST", "tier": "BUDGET"}
        response = requests.post(f"{base_url}/client/adapt", json=adapt_request)
        adaptation = response.json()
        print(f"✅ Adapted Tone: {adaptation['adapted_tone']} for {adaptation['client_tier']}")
    except Exception as e:
        print(f"❌ Client Adaptation Failed: {e}")

    # 7. Test Proposal Comparison
    print("\n7. Testing Proposal Comparison...")
    try:
        proposal_v2 = proposal_v1.copy()
        proposal_v2["id"] = "PROP_REVISED"
        proposal_v2["quotation"]["total_final"] += 200000
        
        compare_request = {"p1": proposal_v1, "p2": proposal_v2}
        response = requests.post(f"{base_url}/version/compare", json=compare_request)
        comparison = response.json()
        print(f"✅ Comparison Complete. Price Diff: {comparison['price_difference']}")
        print(f"   Summary: {comparison['comparison_summary']}")
    except Exception as e:
        print(f"❌ Proposal Comparison Failed: {e}")

    # 8. Test Trace Intelligence
    print("\n8. Testing Proposal Traces...")
    try:
        response = requests.get(f"{base_url}/traces?proposal_id={proposal_v1['id']}")
        traces = response.json()
        print(f"✅ Traces Retrieved: {len(traces)} traces")
        print(f"   Logic Chain: {traces[0]['logic_chain']}")
    except Exception as e:
        print(f"❌ Trace Intelligence Failed: {e}")

    # 9. Test Recommendations
    print("\n9. Testing Recommendations...")
    try:
        response = requests.get(f"{base_url}/recommendations?proposal_id={proposal_v1['id']}")
        recs = response.json()
        print(f"✅ Recommendations: {len(recs)} suggestions found")
    except Exception as e:
        print(f"❌ Recommendations Failed: {e}")

    # 10. Test Export Preview
    print("\n10. Testing Export Preview...")
    try:
        response = requests.get(f"{base_url}/export/preview?proposal_id={proposal_v1['id']}")
        preview = response.json()
        print(f"✅ Export Preview: Ready={preview['export_ready']}, URL={preview['preview_url']}")
    except Exception as e:
        print(f"❌ Export Preview Failed: {e}")

    print("\n" + "="*60)
    print("PHASE 28.4 VALIDATION COMPLETE")
    print("="*60)

if __name__ == "__main__":
    test_proposal_intelligence()
