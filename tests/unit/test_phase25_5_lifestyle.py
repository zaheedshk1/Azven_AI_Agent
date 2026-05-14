import pytest
from src.client_ai.memory.engines.lifestyle_evolution_engine import LifestyleEvolutionEngine
from src.client_ai.memory.models.memory_models import LifestyleMemory, PreferenceSnapshot, MemoryDomain, PreferenceSignal

def test_lifestyle_update():
    engine = LifestyleEvolutionEngine()
    memory = LifestyleMemory()
    snapshot = PreferenceSnapshot(
        project_id="P1",
        domain=MemoryDomain.LIFESTYLE,
        key="WORK_FROM_HOME",
        value=True,
        signal=PreferenceSignal.NEUTRAL,
        confidence=1.0
    )
    updated = engine.update_lifestyle_memory(memory, snapshot)
    assert updated.work_from_home is True

def test_evolution_detection():
    engine = LifestyleEvolutionEngine()
    history = [
        {"family_stage": "BACHELOR"},
        {"family_stage": "MARRIED"},
        {"family_stage": "COUPLE_WITH_KIDS"}
    ]
    evolutions = engine.detect_evolution(history)
    assert any("Family evolved" in e for e in evolutions)
