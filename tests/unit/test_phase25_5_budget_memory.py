import pytest
from src.client_ai.memory.engines.budget_memory_engine import BudgetMemoryEngine
from src.client_ai.memory.models.memory_models import BudgetMemory, PreferenceSnapshot, MemoryDomain, PreferenceSignal

def test_budget_memory():
    engine = BudgetMemoryEngine()
    memory = BudgetMemory()
    snapshot = PreferenceSnapshot(
        project_id="P1",
        domain=MemoryDomain.BUDGET,
        key="SPENDING_RANGE",
        value=0.9, # Luxury
        signal=PreferenceSignal.POSITIVE,
        confidence=1.0,
        context={"room": "KITCHEN"}
    )
    
    updated = engine.update_budget_memory(memory, snapshot)
    assert updated.spending_range_preferences["KITCHEN"] > 0.5
    
def test_luxury_acceptance():
    engine = BudgetMemoryEngine()
    memory = BudgetMemory(luxury_acceptance_score=0.5)
    snapshot = PreferenceSnapshot(
        project_id="P1",
        domain=MemoryDomain.BUDGET,
        key="LUXURY_UPGRADE",
        value=None,
        signal=PreferenceSignal.POSITIVE,
        confidence=1.0
    )
    updated = engine.update_budget_memory(memory, snapshot)
    assert updated.luxury_acceptance_score > 0.5
