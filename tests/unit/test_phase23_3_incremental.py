import pytest
from src.compliance.realtime.affected_zone_detector import AffectedZoneDetector
from src.design_studio_ai.sync.sync_models import SyncUpdate, SyncUpdateType, GeometryDelta

@pytest.fixture
def detector():
    return AffectedZoneDetector()

def test_affected_room_detection(detector):
    # Setup topology: Room R1 consists of walls W1, W2, W3, W4
    topology = [
        {"id": "R1", "type": "ROOM", "elements": ["W1", "W2", "W3", "W4"]},
        {"relationship": "ADJACENT", "rooms": ["R1", "R2"], "shared_elements": ["W2"]}
    ]
    
    # Update Wall W2
    update = SyncUpdate(
        session_id="S1", version=1, update_type=SyncUpdateType.INCREMENTAL,
        deltas=[GeometryDelta(element_id="W2", element_type="WALL", action="MODIFY")]
    )
    
    affected = detector.detect_affected_zones(update, topology)
    
    # Both R1 and R2 should be affected because they share W2
    assert "R1" in affected
    assert "R2" in affected

def test_direct_room_impact(detector):
    update = SyncUpdate(
        session_id="S1", version=1, update_type=SyncUpdateType.INCREMENTAL,
        deltas=[GeometryDelta(element_id="R5", element_type="ROOM", action="MODIFY")]
    )
    
    affected = detector.detect_affected_zones(update, [])
    assert "R5" in affected
    assert len(affected) == 1
