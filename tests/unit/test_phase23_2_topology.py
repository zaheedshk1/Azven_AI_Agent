import pytest
from src.design_studio_ai.sync.geometry_sync_engine import GeometrySyncEngine
from src.design_studio_ai.sync.sync_models import SyncUpdate, SyncUpdateType, GeometryDelta

@pytest.fixture
def engine():
    return GeometrySyncEngine()

def test_topology_refresh_on_incremental(engine):
    session_id = "SESS_TOP_1"
    
    # 1. Create a closed room loop
    room_geo = {
        "walls": [
            ((0, 0), (5000, 0)),
            ((5000, 0), (5000, 5000)),
            ((5000, 5000), (0, 5000)),
            ((0, 5000), (0, 0))
        ]
    }
    
    # 2. Add another adjacent room incrementally
    engine.process_sync_update(SyncUpdate(
        session_id=session_id, version=0, update_type=SyncUpdateType.FULL, full_geometry=room_geo
    ))
    
    # Initially 0 adjacencies (only 1 room)
    state1 = engine.get_state(session_id)
    assert len(state1.topology) == 0
    
    # Add adjacent walls
    walls_adj = [
        ((5000, 0), (10000, 0)),
        ((10000, 0), (10000, 5000)),
        ((10000, 5000), (5000, 5000))
    ]
    
    deltas = [
        GeometryDelta(element_id=f"AW{i}", element_type="WALL", action="ADD", new_data=w)
        for i, w in enumerate(walls_adj)
    ]
    
    update = SyncUpdate(
        session_id=session_id,
        version=1,
        update_type=SyncUpdateType.INCREMENTAL,
        deltas=deltas
    )
    
    result = engine.process_sync_update(update)
    assert result["success"] is True
    # Now topology should have the adjacency between Room 1 and Room 2
    assert len(result["state"]["topology"]) > 0
    assert any(rel["relationship"] == "ADJACENT" for rel in result["state"]["topology"])
