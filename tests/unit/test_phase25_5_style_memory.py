import pytest
from src.client_ai.memory.engines.style_memory_engine import StyleMemoryEngine
from src.client_ai.memory.models.memory_models import StyleMemory, PreferenceSnapshot, MemoryDomain, PreferenceSignal

def test_style_reinforcement():
    engine = StyleMemoryEngine()
    memory = StyleMemory()
    snapshot = PreferenceSnapshot(
        project_id="P1",
        domain=MemoryDomain.STYLE,
        key="MODERN",
        value=None,
        signal=PreferenceSignal.POSITIVE,
        confidence=1.0
    )
    
    updated = engine.update_style_memory(memory, snapshot)
    assert updated.preferred_styles["MODERN"] > 0.0
    
    # Second reinforcement
    updated = engine.update_style_memory(updated, snapshot)
    assert updated.preferred_styles["MODERN"] > 0.1

def test_style_rejection():
    engine = StyleMemoryEngine()
    memory = StyleMemory(preferred_styles={"INDUSTRIAL": 0.5})
    snapshot = PreferenceSnapshot(
        project_id="P1",
        domain=MemoryDomain.STYLE,
        key="INDUSTRIAL",
        value=None,
        signal=PreferenceSignal.NEGATIVE,
        confidence=1.0
    )
    
    updated = engine.update_style_memory(memory, snapshot)
    assert "INDUSTRIAL" in updated.rejected_styles
    assert updated.preferred_styles["INDUSTRIAL"] < 0.5

def test_pattern_detection():
    engine = StyleMemoryEngine()
    memory = StyleMemory(
        preferred_styles={"WARM_MINIMAL": 0.8},
        luxury_inclination=0.9,
        minimal_maximal_bias=0.1
    )
    patterns = engine.detect_patterns(memory)
    assert any("WARM_MINIMAL" in p for p in patterns)
    assert any("luxury" in p.lower() for p in patterns)
    assert any("minimalist" in p.lower() for p in patterns)
