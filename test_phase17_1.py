import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.planning.agents.space_planner import SpacePlanner

def test_space_planning():
    print("\n[1/4] Testing Adjacency & Zoning Logic...")
    planner = SpacePlanner()
    
    rooms = [
        {"room_id": "R1", "name": "Kitchen", "room_type": "KITCHEN", "adjacencies": ["R2"]},
        {"room_id": "R2", "name": "Dining", "room_type": "DINING", "adjacencies": ["R1", "R3"]},
        {"room_id": "R3", "name": "Bedroom", "room_type": "BEDROOM", "adjacencies": ["R2"]}
    ]
    
    result = planner.analyze_spatial_configuration("PRJ-DEMO", rooms)
    
    assert result["score"] > 0
    assert len(result["zones"]) == 3 # SERVICE, SEMI_PUBLIC, PRIVATE
    print("✔ Adjacency and zoning analysis successful.")

def test_circulation_logic():
    print("\n[2/4] Testing Circulation Logic...")
    planner = SpacePlanner()
    
    # Isolated room case
    rooms = [
        {"room_id": "R1", "name": "Room A", "room_type": "LIVING", "adjacencies": []}
    ]
    
    result = planner.analyze_spatial_configuration("PRJ-ISOLATED", rooms)
    assert any("is isolated" in b for b in result["circulation"]["bottlenecks"])
    print("✔ Circulation bottleneck detection successful.")

def test_privacy_reasoning():
    print("\n[3/4] Testing Privacy Hierarchy...")
    planner = SpacePlanner()
    
    # Public to Private jump (Foyer to Bedroom directly)
    rooms = [
        {"room_id": "R1", "name": "Foyer", "room_type": "FOYER", "adjacencies": ["R2"]},
        {"room_id": "R2", "name": "Bedroom", "room_type": "BEDROOM", "adjacencies": ["R1"]}
    ]
    
    result = planner.analyze_spatial_configuration("PRJ-PRIVACY", rooms)
    assert any("skips privacy hierarchy levels" in v["reason"] for v in result["violations"])
    print("✔ Privacy violation detection successful.")

def test_recommendation_generation():
    print("\n[4/4] Testing Recommendations...")
    planner = SpacePlanner()
    
    # Hospital case: ICU not connected to Emergency
    rooms = [
        {"room_id": "R1", "name": "ICU", "room_type": "ICU", "adjacencies": ["R2"]},
        {"room_id": "R2", "name": "Waiting", "room_type": "WAITING", "adjacencies": ["R1"]}
    ]
    
    result = planner.analyze_spatial_configuration("PRJ-HOSPITAL", rooms)
    assert any("Connect ICU (ICU) to a EMERGENCY" in r for r in result["recommendations"])
    print("✔ Spatial recommendations generated successfully.")

if __name__ == "__main__":
    try:
        test_space_planning()
        test_circulation_logic()
        test_privacy_reasoning()
        test_recommendation_generation()
        print("\n✅ PHASE 17.1: SPACE PLANNING AGENT VALIDATED SUCCESSFULLY")
        print("Phase 17.1 complete")
    except Exception as e:
        print(f"\n❌ Validation failed: {e}")
        sys.exit(1)
