import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from src.planning.layout.engine.layout_orchestrator import LayoutOrchestrator

def test_layout_intelligence():
    print("\n[1/5] Testing Layout Quality Analysis...")
    orchestrator = LayoutOrchestrator()
    data = {
        "project_id": "P1",
        "rooms": [
            {"room_id": "R1", "name": "Kitchen", "type": "KITCHEN", "adjacencies": ["R2"], "has_exterior_wall": True, "area": 10},
            {"room_id": "R2", "name": "Dining", "type": "DINING", "adjacencies": ["R1"], "has_exterior_wall": True, "area": 15}
        ],
        "total_area": 30,
        "circulation_area": 5
    }
    result = orchestrator.analyze_layout(data)
    assert result["score"]["overall_score"] > 0
    print("✔ Layout analysis orchestrated successfully.")

def test_efficiency_intelligence():
    print("\n[2/5] Testing Efficiency Intelligence...")
    orchestrator = LayoutOrchestrator()
    # 50% circulation waste
    data = {"rooms": [], "total_area": 100, "circulation_area": 50}
    res = orchestrator.efficiency_engine.analyze_efficiency(
        orchestrator.efficiency_engine.analyze_efficiency.__globals__['LayoutModel'](project_id="T", rooms=[], total_area=100, circulation_area=50)
    )
    assert res.usable_area_ratio == 0.5
    assert len(res.recommendations) > 0
    print("✔ Circulation efficiency detection successful.")

def test_daylight_intelligence():
    print("\n[3/5] Testing Daylight Intelligence...")
    orchestrator = LayoutOrchestrator()
    # Internal room
    data = {"rooms": [{"room_id": "R1", "name": "Dark Room", "type": "BEDROOM", "has_exterior_wall": False, "area": 10}]}
    from src.planning.layout.models.layout_model import LayoutModel, RoomLayout
    layout = LayoutModel(project_id="T", rooms=[RoomLayout(**data["rooms"][0])])
    res = orchestrator.daylight_engine.analyze_daylight(layout)
    assert "R1" in res.dark_rooms
    print("✔ Daylight reasoning successful.")

def test_ventilation_intelligence():
    print("\n[4/5] Testing Ventilation Intelligence...")
    orchestrator = LayoutOrchestrator()
    # Non-ventilated toilet
    rooms = [{"room_id": "R1", "name": "Toilet", "type": "TOILET", "has_exterior_wall": False, "area": 5}]
    from src.planning.layout.models.layout_model import LayoutModel, RoomLayout
    layout = LayoutModel(project_id="T", rooms=[RoomLayout(**rooms[0])])
    res = orchestrator.ventilation_engine.analyze_ventilation(layout)
    assert res.ventilated_toilets_ratio == 0.0
    print("✔ Ventilation reasoning successful.")

def test_optimization_recommendations():
    print("\n[5/5] Testing Optimization Recommendations...")
    orchestrator = LayoutOrchestrator()
    data = {
        "rooms": [{"room_id": "R1", "name": "Kitchen", "type": "KITCHEN", "adjacencies": []}, {"room_id": "R2", "name": "Dining", "type": "DINING", "adjacencies": []}]
    }
    result = orchestrator.analyze_layout(data)
    assert any("Kitchen to Dining" in o for o in result["optimizations"])
    print("✔ Layout optimization suggestions generated successfully.")

if __name__ == "__main__":
    try:
        test_layout_intelligence()
        test_efficiency_intelligence()
        test_daylight_intelligence()
        test_ventilation_intelligence()
        test_optimization_recommendations()
        print("\n✅ PHASE 17.3: LAYOUT INTELLIGENCE ENGINE VALIDATED SUCCESSFULLY")
        print("Phase 17.3 complete")
    except Exception as e:
        print(f"\n❌ Validation failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
