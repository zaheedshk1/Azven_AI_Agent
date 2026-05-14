import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.planning.multifloor.engine.multifloor_orchestrator import MultiFloorOrchestrator

def test_vertical_planning():
    print("\n[1/4] Testing Vertical Zoning Logic...")
    orchestrator = MultiFloorOrchestrator()
    data = {
        "floors": [
            {"level": 0, "zone_type": "PRIVATE"},
            {"level": 1, "zone_type": "PUBLIC"}
        ]
    }
    result = orchestrator.analyze_tower(data)
    assert len(result["analysis"]["zoning"]["violations"]) > 0
    print("✔ Vertical zoning transition detection successful.")

def test_evacuation_continuity():
    print("\n[2/4] Testing Evacuation Continuity...")
    orchestrator = MultiFloorOrchestrator()
    data = {
        "floors": [{"level": 0}, {"level": 1}, {"level": 2}],
        "stairs": [{"id": "S1", "starting_floor": 2, "ending_floor": 1}] # Discontinuous
    }
    result = orchestrator.analyze_tower(data)
    assert len(result["analysis"]["evacuation"]["bottlenecks"]) > 0
    print("✔ Discontinuous egress path detection successful.")

def test_elevator_adequacy():
    print("\n[3/4] Testing Elevator Capacity...")
    orchestrator = MultiFloorOrchestrator()
    data = {
        "floors": [{"level": 0, "rooms": [{"type": "HALL", "occupancy": 1000}]}],
        "elevators": [{"id": "E1", "capacity_persons": 5, "floors_served": [0]}]
    }
    # Req: 1000/100 = 10. Actual: 5. 5/10 = 0.5.
    result = orchestrator.analyze_tower(data)
    assert result["analysis"]["elevators"]["is_adequate"] is False
    print("✔ Elevator capacity inadequacy detection successful.")

def test_vertical_optimization():
    print("\n[4/4] Testing Multi-Floor Optimization...")
    orchestrator = MultiFloorOrchestrator()
    data = {
        "floors": [{"level": 0}, {"level": 1}],
        "elevators": [],
        "stairs": []
    }
    result = orchestrator.analyze_tower(data)
    assert len(result["score"]["recommendations"]) > 0
    print("✔ Multi-floor planning recommendations generated successfully.")

if __name__ == "__main__":
    try:
        test_vertical_planning()
        test_evacuation_continuity()
        test_elevator_adequacy()
        test_vertical_optimization()
        print("\n✅ PHASE 17.4: MULTI-FLOOR PLANNING INTELLIGENCE VALIDATED SUCCESSFULLY")
        print("Phase 17.4 complete")
    except Exception as e:
        print(f"\n❌ Validation failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
