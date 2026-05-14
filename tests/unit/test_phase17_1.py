import pytest
from src.planning.agents.space_planner import SpacePlanner
from src.planning.models.room_model import ZoneType

@pytest.fixture
def space_planner():
    return SpacePlanner()

def test_full_spatial_analysis(space_planner):
    rooms_data = [
        {"room_id": "R1", "name": "Kitchen", "room_type": "KITCHEN", "adjacencies": ["R2"]},
        {"room_id": "R2", "name": "Dining", "room_type": "DINING", "adjacencies": ["R1", "R3"]},
        {"room_id": "R3", "name": "Bedroom", "room_type": "BEDROOM", "adjacencies": ["R2"]},
        {"room_id": "R4", "name": "Staircase", "room_type": "STAIRCASE", "adjacencies": ["R2"]}
    ]
    
    result = space_planner.analyze_spatial_configuration("PRJ-PLAN-001", rooms_data)
    
    # 1. Verify Zoning
    zones = result["zones"]
    assert any(z["type"] == ZoneType.SERVICE for z in zones) # Kitchen
    assert any(z["type"] == ZoneType.PRIVATE for z in zones) # Bedroom
    
    # 2. Verify Adjacency Conflicts
    # Dining (Semi-Public) and Bedroom (Private) is a valid transition (1 level jump)
    # Kitchen (Service) and Dining (Semi-Public) is a valid transition (0 level jump in hierarchy)
    # Let's add a violation: Kitchen to Bedroom directly
    rooms_data_violation = [
        {"room_id": "R1", "name": "Kitchen", "room_type": "KITCHEN", "adjacencies": ["R3"]},
        {"room_id": "R3", "name": "Bedroom", "room_type": "BEDROOM", "adjacencies": ["R1"]}
    ]
    result_v = space_planner.analyze_spatial_configuration("PRJ-VIOLATION", rooms_data_violation)
    # Kitchen (Service=2) to Bedroom (Private=3) is level diff 1. 
    # Let's try Kitchen (Service=2) to Waiting (Public=1).
    rooms_data_v2 = [
        {"room_id": "R1", "name": "Kitchen", "room_type": "KITCHEN", "adjacencies": ["R5"]},
        {"room_id": "R5", "name": "Waiting", "room_type": "WAITING", "adjacencies": ["R1"]}
    ]
    result_v2 = space_planner.analyze_spatial_configuration("PRJ-VIOLATION-2", rooms_data_v2)
    # Service(2) to Public(1) is diff 1. Valid.
    
    # Adjacency Engine: ("KITCHEN", "BEDROOM"): 2 (Low score -> Conflict)
    assert any(v["type"] == "ADJACENCY_CONFLICT" for v in result_v["violations"])

def test_circulation_analysis(space_planner):
    # Test accessibility to egress
    rooms_no_egress = [
        {"room_id": "R1", "name": "Living", "room_type": "LIVING", "adjacencies": ["R2"]},
        {"room_id": "R2", "name": "Kitchen", "room_type": "KITCHEN", "adjacencies": ["R1"]}
    ]
    result = space_planner.analyze_spatial_configuration("PRJ-NO-EGRESS", rooms_no_egress)
    assert any("CRITICAL: No emergency egress" in b for b in result["circulation"]["bottlenecks"])

def test_recommendation_generation(space_planner):
    rooms_missing_dining = [
        {"room_id": "R1", "name": "Kitchen", "room_type": "KITCHEN", "adjacencies": []}
    ]
    result = space_planner.analyze_spatial_configuration("PRJ-REC", rooms_missing_dining)
    assert any("Connect Kitchen (KITCHEN) to a DINING" in r for r in result["recommendations"])

if __name__ == "__main__":
    pytest.main([__file__])
