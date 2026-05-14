import pytest
from src.planning.layout.engine.layout_orchestrator import LayoutOrchestrator

@pytest.fixture
def orchestrator():
    return LayoutOrchestrator()

def test_layout_quality_analysis(orchestrator):
    data = {
        "project_id": "PRJ-LAYOUT-001",
        "rooms": [
            {"room_id": "R1", "name": "Kitchen", "type": "KITCHEN", "adjacencies": ["R2"], "has_exterior_wall": True, "area": 15.0},
            {"room_id": "R2", "name": "Dining", "type": "DINING", "adjacencies": ["R1", "R3"], "has_exterior_wall": True, "area": 20.0},
            {"room_id": "R3", "name": "Living", "type": "LIVING", "adjacencies": ["R2", "R4"], "has_exterior_wall": True, "area": 30.0},
            {"room_id": "R4", "name": "Bedroom", "type": "BEDROOM", "adjacencies": ["R3"], "has_exterior_wall": False, "area": 15.0}, # Dark bedroom
            {"room_id": "R5", "name": "Toilet", "type": "TOILET", "adjacencies": ["R4"], "has_exterior_wall": False, "area": 5.0} # Non-ventilated toilet
        ],
        "circulation_area": 20.0,
        "total_area": 105.0
    }
    
    result = orchestrator.analyze_layout(data)
    
    # 1. Verify Efficiency
    assert result["analysis"]["efficiency"]["usable_area_ratio"] == 0.81 # (105-20)/105
    
    # 2. Verify Flow
    # Kitchen (R1) is adjacent to Dining (R2) -> Good flow
    # Living (R3) is adjacent to Bedroom (R4) -> Bad flow (privacy)
    flow_analyses = result["analysis"]["flow"]["analyses"]
    assert any(a["path_name"] == "Kitchen to Dining" and a["efficiency_score"] == 1.0 for a in flow_analyses)
    assert any(a["path_name"] == "Living to Bedroom" and a["efficiency_score"] == 0.5 for a in flow_analyses)
    
    # 3. Verify Daylight
    assert "R4" in result["analysis"]["daylight"]["dark_rooms"]
    assert any("Critical: Bedroom" in r for r in result["analysis"]["daylight"]["reasoning"])
    
    # 4. Verify Ventilation
    assert result["analysis"]["ventilation"]["ventilated_toilets_ratio"] == 0.0
    assert "R4" in result["analysis"]["ventilation"]["isolated_pockets"]

def test_optimization_generation(orchestrator):
    data = {
        "rooms": [
            {"room_id": "R1", "name": "Internal Toilet", "type": "TOILET", "has_exterior_wall": False, "area": 4.0}
        ],
        "total_area": 20.0,
        "circulation_area": 10.0 # 50% efficiency
    }
    result = orchestrator.analyze_layout(data)
    assert any("Poor toilet ventilation" in o for o in result["optimizations"])
    assert any("Layout is highly inefficient" in o for o in result["optimizations"])

if __name__ == "__main__":
    pytest.main([__file__])
