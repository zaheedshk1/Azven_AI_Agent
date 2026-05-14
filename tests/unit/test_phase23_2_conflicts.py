import pytest
from src.design_studio_ai.sync.geometry_sync_engine import GeometrySyncEngine
from src.design_studio_ai.sync.sync_models import SyncUpdate, SyncUpdateType

@pytest.fixture
def engine():
    return GeometrySyncEngine()

def test_stale_version_conflict(engine):
    session_id = "SESS_CONF_1"
    
    # 1. Initial Sync (Version becomes 1)
    engine.process_sync_update(SyncUpdate(
        session_id=session_id, version=0, update_type=SyncUpdateType.FULL, full_geometry={"walls": []}
    ))
    
    # 2. Update with Version 0 (Stale)
    stale_update = SyncUpdate(
        session_id=session_id,
        version=0,
        update_type=SyncUpdateType.INCREMENTAL,
        deltas=[]
    )
    
    result = engine.process_sync_update(stale_update)
    assert result["success"] is False
    assert any(c["conflict_type"] == "STALE_VERSION" for c in result["conflicts"])
    assert result["version"] == 1

def test_empty_incremental_conflict(engine):
    session_id = "SESS_CONF_2"
    
    # Version 0 -> 1
    engine.process_sync_update(SyncUpdate(
        session_id=session_id, version=0, update_type=SyncUpdateType.FULL, full_geometry={"walls": []}
    ))
    
    # Empty incremental update
    empty_update = SyncUpdate(
        session_id=session_id,
        version=1,
        update_type=SyncUpdateType.INCREMENTAL,
        deltas=[]
    )
    
    result = engine.process_sync_update(empty_update)
    assert result["success"] is True # It's not a fatal conflict, but it should be recorded
    assert any(c["conflict_type"] == "EMPTY_UPDATE" for c in result["conflicts"])
