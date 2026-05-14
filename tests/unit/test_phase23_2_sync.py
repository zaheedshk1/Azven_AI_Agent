import pytest
from src.design_studio_ai.sync.geometry_sync_engine import GeometrySyncEngine
from src.design_studio_ai.sync.sync_models import SyncUpdate, SyncUpdateType, GeometryDelta

@pytest.fixture
def engine():
    return GeometrySyncEngine()

def test_full_sync_initialization(engine):
    session_id = "SESS_001"
    geometry = {
        "walls": [((0,0), (5000,0)), ((5000,0), (5000,5000))]
    }
    
    update = SyncUpdate(
        session_id=session_id,
        version=0,
        update_type=SyncUpdateType.FULL,
        full_geometry=geometry
    )
    
    result = engine.process_sync_update(update)
    assert result["success"] is True
    assert result["version"] == 1
    assert result["state"]["geometry"] == geometry
    assert engine.get_state(session_id).version == 1

def test_incremental_update_flow(engine):
    session_id = "SESS_002"
    
    # 1. Initial Full Sync
    initial_geo = {"walls": [((0,0), (5000,0))]}
    engine.process_sync_update(SyncUpdate(
        session_id=session_id, version=0, update_type=SyncUpdateType.FULL, full_geometry=initial_geo
    ))
    
    # 2. Incremental Add
    wall_add = ((5000,0), (5000,5000))
    update = SyncUpdate(
        session_id=session_id,
        version=1,
        update_type=SyncUpdateType.INCREMENTAL,
        deltas=[GeometryDelta(element_id="W2", element_type="WALL", action="ADD", new_data=wall_add)]
    )
    
    result = engine.process_sync_update(update)
    assert result["success"] is True
    assert result["version"] == 2
    assert wall_add in result["state"]["geometry"]["walls"]
    assert len(result["state"]["geometry"]["walls"]) == 2

def test_sync_status(engine):
    session_id = "SESS_003"
    engine.process_sync_update(SyncUpdate(
        session_id=session_id, version=0, update_type=SyncUpdateType.FULL, full_geometry={"walls": []}
    ))
    
    status = engine.get_session_status(session_id)
    assert status.session_id == session_id
    assert status.current_version == 1
    assert status.is_synchronized is True
