import pytest
from src.client_ai.memory.engines.material_memory_engine import MaterialMemoryEngine
from src.client_ai.memory.models.memory_models import MaterialMemory, PreferenceSnapshot, MemoryDomain, PreferenceSignal

def test_material_memory():
    engine = MaterialMemoryEngine()
    memory = MaterialMemory()
    snapshot = PreferenceSnapshot(
        project_id="P1",
        domain=MemoryDomain.MATERIAL,
        key="ITALIAN_MARBLE",
        value=None,
        signal=PreferenceSignal.POSITIVE,
        confidence=1.0,
        context={"finish": "polished"}
    )
    
    updated = engine.update_material_memory(memory, snapshot)
    assert updated.preferred_materials["ITALIAN_MARBLE"] > 0
    assert updated.finish_preferences["polished"] > 0

def test_material_ranking():
    engine = MaterialMemoryEngine()
    memory = MaterialMemory(preferred_materials={"WOOD": 0.5, "MARBLE": 0.9, "GLASS": 0.2})
    ranked = engine.rank_materials(memory)
    assert ranked == ["MARBLE", "WOOD", "GLASS"]
