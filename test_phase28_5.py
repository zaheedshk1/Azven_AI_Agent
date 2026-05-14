import json
import requests
from typing import Dict, Any

def test_portfolio_intelligence():
    print("\n" + "="*60)
    print("PHASE 28.5: PORTFOLIO & PRESENTATION INTELLIGENCE VALIDATION")
    print("="*60)

    base_url = "http://localhost:8000/portfolio"
    
    # 1. Test Portfolio Generation
    print("\n1. Testing Portfolio Generation...")
    portfolio_request = {
        "title": "Luxury Villa Collection 2026",
        "project_ids": ["PROJ_VILLA_001", "PROJ_VILLA_002", "PROJ_VILLA_003"],
        "tier": "LUXURY",
        "persona": "HOMEOWNER"
    }
    try:
        response = requests.post(f"{base_url}/generate", json=portfolio_request)
        if response.status_code != 200:
            print(f"❌ Portfolio Generation Failed: {response.status_code} - {response.text}")
            return
        portfolio = response.json()
        print(f"✅ Portfolio Generated: {portfolio['id']}")
        print(f"   Title: {portfolio['title']}")
        print(f"   Projects Count: {len(portfolio['projects'])}")
        print(f"   Case Studies: {len(portfolio['case_studies'])}")
        portfolio_id = portfolio['id']
    except Exception as e:
        print(f"❌ Portfolio Generation Failed: {e}")

    # 2. Test Case Study Creation
    print("\n2. Testing Case Study Creation...")
    try:
        response = requests.post(f"{base_url}/case-study/create", json={"title": "Modern Penthouse Transformation"})
        case_study = response.json()
        print(f"✅ Case Study Created: {case_study['id']}")
        print(f"   Impact: {case_study['final_impact_narrative'][:50]}...")
    except Exception as e:
        print(f"❌ Case Study Creation Failed: {e}")

    # 3. Test Project Categorization
    print("\n3. Testing Project Categorization...")
    try:
        response = requests.get(f"{base_url}/project/categorize?complexity=HIGH&style=MINIMAL_LUXURY")
        category = response.json()
        print(f"✅ Project Categorized: {category['luxury_level']} Luxury, Style: {category['design_style']}")
    except Exception as e:
        print(f"❌ Project Categorization Failed: {e}")

    # 4. Test Storytelling Narrative
    print("\n4. Testing Storytelling Narrative...")
    try:
        response = requests.get(f"{base_url}/storytelling/generate?project_name=Emerald_Heights")
        story = response.json()
        print(f"✅ Storytelling Narrative Generated: {story['transformation_highlights'][0]}")
    except Exception as e:
        print(f"❌ Storytelling Narrative Failed: {e}")

    # 5. Test Presentation Building
    print("\n5. Testing Presentation Building...")
    try:
        deck_request = {"title": "Q2 Business Update", "persona": "BUILDER"}
        response = requests.post(f"{base_url}/presentation/build", json=deck_request)
        deck = response.json()
        print(f"✅ Presentation Deck Built: {deck['id']}")
        print(f"   Slides: {len(deck['slides'])}")
        print(f"   Branding Tone: {deck['branding']['tone']}")
    except Exception as e:
        print(f"❌ Presentation Building Failed: {e}")

    # 6. Test Slide Optimization
    print("\n6. Testing Slide Optimization...")
    try:
        # Re-use the deck from previous step
        response = requests.post(f"{base_url}/slides/optimize", json=deck)
        optimized = response.json()
        print(f"✅ Slides Optimized. Sequencing Logic: {optimized['sequencing_logic']}")
    except Exception as e:
        print(f"❌ Slide Optimization Failed: {e}")

    # 7. Test Persona Adaptation
    print("\n7. Testing Persona Adaptation...")
    try:
        response = requests.get(f"{base_url}/persona/adapt?persona=BUILDER")
        adaptation = response.json()
        print(f"✅ Persona Adaptation Profile: Tone={adaptation['tone_adaptation']}, Detail={adaptation['detail_depth']}")
    except Exception as e:
        print(f"❌ Persona Adaptation Failed: {e}")

    # 8. Test Branding Analysis
    print("\n8. Testing Branding Analysis...")
    try:
        response = requests.get(f"{base_url}/branding/analyze?tier=LUXURY")
        branding = response.json()
        print(f"✅ Branding Profile: Tone={branding['tone']}, Styling={branding['styling']}")
    except Exception as e:
        print(f"❌ Branding Analysis Failed: {e}")

    # 9. Test Portfolio Traces
    print("\n9. Testing Portfolio Traces...")
    try:
        response = requests.get(f"{base_url}/traces?portfolio_id={portfolio_id}")
        traces = response.json()
        print(f"✅ Traces Retrieved: {len(traces)} trace found")
        print(f"   Reason: {traces[0]['highlight_reason']}")
    except Exception as e:
        print(f"❌ Trace Intelligence Failed: {e}")

    # 10. Test Recommendations
    print("\n10. Testing Recommendations...")
    try:
        response = requests.get(f"{base_url}/recommendations?tier=LUXURY")
        recs = response.json()
        print(f"✅ Recommendations Generated: {len(recs)} projects recommended")
    except Exception as e:
        print(f"❌ Recommendation Failed: {e}")

    # 11. Test Export Preview
    print("\n11. Testing Export Preview...")
    try:
        response = requests.get(f"{base_url}/export/preview?portfolio_id={portfolio_id}")
        preview = response.json()
        print(f"✅ Export Preview: Ready={preview['export_ready']}, URL={preview['preview_url']}")
    except Exception as e:
        print(f"❌ Export Preview Failed: {e}")

    print("\n" + "="*60)
    print("PHASE 28.5 VALIDATION COMPLETE")
    print("="*60)

if __name__ == "__main__":
    test_portfolio_intelligence()
