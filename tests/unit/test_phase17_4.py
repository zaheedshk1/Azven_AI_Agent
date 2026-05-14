import pytest
from src.planning.multifloor.engine.multifloor_orchestrator import MultiFloorOrchestrator

@pytest.fixture
def orchestrator():
    return MultiFloorOrchestrator()

def test_multifloor_orchestration(orchestrator):
    data = {
        "tower_id": "T1",
        "floors": [
            {"floor_id": "F0", "level": 0, "name": "Ground", "zone_type": "PUBLIC", "rooms": [{"room_id": "R1", "type": "FOYER", "occupancy": 50}]},
            {"floor_id": "F1", "level": 1, "name": "Level 1", "zone_type": "PRIVATE", "rooms": [{"room_id": "R2", "type": "BEDROOM", "occupancy": 10}]}
        ],
        "elevators": [{"id": "E1", "capacity_persons": 10, "floors_served": [0, 1]}],
        "stairs": [{"id": "S1", "starting_floor": 1, "ending_floor": 0, "width": 1200}]
    }
    
    result = orchestrator.analyze_tower(data)
    
    assert result["tower_id"] == "T1"
    assert "elevators" in result["analysis"]
    assert "evacuation" in result["analysis"]
    assert result["score"]["overall_score"] > 0

def test_vertical_zoning_violation(orchestrator):
    # Public above Private
    data = {
        "floors": [
            {"floor_id": "F1", "level": 1, "name": "L1", "zone_type": "PRIVATE", "rooms": []},
            {"floor_id": "F2", "level": 2, "name": "L2", "zone_type": "PUBLIC", "rooms": []}
        ]
    }
    result = orchestrator.analyze_tower(data)
    violations = result["analysis"]["zoning"]["violations"]
    assert any("Public floor (2) situated directly above Private floor (1)" in v["reason"] for v in violations)

def test_evacuation_bottleneck(orchestrator):
    # Discontinuous stair
    data = {
        "floors": [
            {"floor_id": "F0", "level": 0, "name": "G", "rooms": []},
            {"floor_id": "F1", "level": 1, "name": "L1", "rooms": []},
            {"floor_id": "F2", "level": 2, "name": "L2", "rooms": []}
        ],
        "stairs": [
            {"id": "S1", "starting_floor": 2, "ending_floor": 1, "width": 1200} # Stops at F1
        ]
    }
    result = orchestrator.analyze_tower(data)
    assert any("Discontinuous egress path" in b for b in result["analysis"]["evacuation"]["bottlenecks"])

def test_elevator_capacity(orchestrator):
    # Insufficient capacity
    # Total occupancy: 500. Req capacity: 500//100 = 5. Actual: 2.
    data = {
        "floors": [
            {"level": 0, "rooms": [{"room_id": "R1", "type": "HALL", "occupancy": 500}]}
        ],
        "elevators": [{"id": "E1", "capacity_persons": 2, "floors_served": [0]}]
    }
    result = orchestrator.analyze_tower(data)
    assert result["analysis"]["elevators"]["is_adequate"] is False
    assert any("Insufficient elevator capacity" in v for v in result["analysis"]["elevators"]["violations"])

if __name__ == "__main__":
    pytest.main([__file__])
