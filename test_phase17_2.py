import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.planning.constraints.engine.constraint_orchestrator import ConstraintOrchestrator

def test_constraint_intelligence():
    print("\n[1/4] Testing Dimensional Intelligence...")
    orchestrator = ConstraintOrchestrator()
    data = {"dimensions": {"corridor_width": 800}} # Below 1000mm
    result = orchestrator.evaluate_compliance("P1", data)
    assert result.dimensional_score < 1.0
    print("✔ Dimensional constraint detection successful.")

def test_occupancy_logic():
    print("\n[2/4] Testing Occupancy Logic...")
    orchestrator = ConstraintOrchestrator()
    # Assembly: 100sqm / 0.6 = 167 people. Door 1000mm = 100 people cap.
    rooms = [{"name": "Hall", "building_type": "ASSEMBLY", "area": 100, "door_width": 1000}]
    res = orchestrator.occ_engine.evaluate_occupancy(rooms)
    assert res.total_load == 167
    assert len(res.violations) > 0
    print("✔ Occupancy load and exit capacity calculation successful.")

def test_accessibility_logic():
    print("\n[3/4] Testing Accessibility Logic...")
    orchestrator = ConstraintOrchestrator()
    data = {"turning_radius": 1200} # Below 1500mm
    res = orchestrator.acc_engine.validate_accessibility(data)
    assert res.is_fully_compliant is False
    print("✔ Accessibility requirement validation successful.")

def test_egress_logic():
    print("\n[4/4] Testing Egress Logic...")
    orchestrator = ConstraintOrchestrator()
    data = {"max_travel_distance": 45000, "has_dead_end": True} # Over 30000mm
    res = orchestrator.egress_engine.analyze_egress(data)
    assert res.analysis.is_safe is False
    assert len(res.violations) >= 2
    print("✔ Egress and travel distance analysis successful.")

if __name__ == "__main__":
    try:
        test_constraint_intelligence()
        test_occupancy_logic()
        test_accessibility_logic()
        test_egress_logic()
        print("\n✅ PHASE 17.2: ARCHITECTURAL CONSTRAINT INTELLIGENCE VALIDATED SUCCESSFULLY")
        print("Phase 17.2 complete")
    except Exception as e:
        print(f"\n❌ Validation failed: {e}")
        sys.exit(1)
