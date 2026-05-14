import pytest
from src.planning.constraints.engine.constraint_orchestrator import ConstraintOrchestrator

@pytest.fixture
def orchestrator():
    return ConstraintOrchestrator()

def test_dimensional_validation(orchestrator):
    data = {
        "dimensions": {
            "corridor_width": 850, # Fail (min 1000)
            "stair_width": 1300, # Pass
            "door_width": 800 # Fail (min 900)
        }
    }
    result = orchestrator.evaluate_compliance("PRJ-DIM", data)
    assert result.dimensional_score < 1.0
    assert len(result.violations) == 2
    assert any("corridor_width" in v.element for v in result.violations)

def test_occupancy_reasoning(orchestrator):
    data = {
        "rooms": [
            {"name": "Hall", "building_type": "ASSEMBLY", "area": 100, "door_width": 1000}
        ]
    }
    # ASSEMBLY factor 0.6 -> 100/0.6 = 167 people
    # Exit capacity 1000/500 * 50 = 100 people
    # 167 > 100 -> Violation
    res = orchestrator.occ_engine.evaluate_occupancy(data["rooms"])
    assert res.total_load == 167
    assert len(res.violations) > 0
    assert "exceeds exit capacity" in res.violations[0]

def test_accessibility_checks(orchestrator):
    data = {
        "accessibility": {
            "turning_radius": 1200, # Fail (min 1500)
            "ramp_slope": 0.05, # Pass (max 0.083)
            "toilet_dims": {"width": 1600, "length": 1800} # Pass
        }
    }
    res = orchestrator.acc_engine.validate_accessibility(data["accessibility"])
    assert res.is_fully_compliant is False
    assert res.score == 0.67 # 2/3 compliant

def test_egress_validation(orchestrator):
    data = {
        "egress": {
            "building_type": "OFFICE",
            "max_travel_distance": 35000, # Fail (max 30000)
            "has_dead_end": True, # Fail
            "exit_access_count": 1,
            "occupancy": 50
        }
    }
    res = orchestrator.egress_engine.analyze_egress(data["egress"])
    assert res.analysis.is_safe is False
    assert len(res.violations) == 3

if __name__ == "__main__":
    pytest.main([__file__])
