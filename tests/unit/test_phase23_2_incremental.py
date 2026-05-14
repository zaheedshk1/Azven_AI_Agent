import pytest
from src.design_studio_ai.sync.incremental_updater import IncrementalGeometryUpdater
from src.design_studio_ai.sync.sync_models import SyncUpdate, SyncUpdateType, GeometryDelta

@pytest.fixture
def updater():
    return IncrementalGeometryUpdater()

def test_incremental_add_delete(updater):
    session_id = "SESS_INC_1"
    
    # ADD
    wall1 = {"id": "W1", "points": ((0,0), (1000,0))}
    update_add = SyncUpdate(
        session_id=session_id,
        version=0,
        update_type=SyncUpdateType.INCREMENTAL,
        deltas=[GeometryDelta(element_id="W1", element_type="WALL", action="ADD", new_data=wall1)]
    )
    
    geo = updater.apply_update(update_add)
    assert wall1 in geo["walls"]
    
    # DELETE
    update_del = SyncUpdate(
        session_id=session_id,
        version=1,
        update_type=SyncUpdateType.INCREMENTAL,
        deltas=[GeometryDelta(element_id="W1", element_type="WALL", action="DELETE", old_data=wall1)]
    )
    
    geo2 = updater.apply_update(update_del)
    assert wall1 not in geo2["walls"]
    assert len(geo2["walls"]) == 0

def test_incremental_modify(updater):
    session_id = "SESS_INC_2"
    wall_old = {"id": "W2", "points": ((0,0), (1000,0))}
    wall_new = {"id": "W2", "points": ((0,0), (2000,0))}
    
    updater.set_geometry(session_id, {"walls": [wall_old], "openings": []})
    
    update_mod = SyncUpdate(
        session_id=session_id,
        version=1,
        update_type=SyncUpdateType.INCREMENTAL,
        deltas=[GeometryDelta(
            element_id="W2", element_type="WALL", action="MODIFY", 
            old_data=wall_old, new_data=wall_new
        )]
    )
    
    geo = updater.apply_update(update_mod)
    assert wall_new in geo["walls"]
    assert wall_old not in geo["walls"]
    assert len(geo["walls"]) == 1
