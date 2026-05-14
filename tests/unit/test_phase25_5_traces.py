import pytest
from src.client_ai.memory.services.client_memory_service import client_memory_service
from src.client_ai.memory.models.memory_models import PreferenceSnapshot, MemoryDomain, PreferenceSignal

def test_memory_traces():
    client_id = "TEST_CLIENT_TRACE"
    snapshot = PreferenceSnapshot(
        project_id="P1",
        domain=MemoryDomain.MATERIAL,
        key="BRASS",
        value=None,
        signal=PreferenceSignal.POSITIVE,
        confidence=0.8
    )
    
    trace = client_memory_service.record_preference(client_id, snapshot)
    assert trace.client_id == client_id
    assert trace.domain == MemoryDomain.MATERIAL
    assert len(trace.logic) > 0
    assert trace.confidence_score == 0.8
