import pytest
from src.interior_ai.boq.boq_trace import BOQTraceEngine

def test_boq_trace_generation():
    engine = BOQTraceEngine()
    trace = engine.generate_trace("TEST_OP", ["Step 1", "Step 2"], 0.8)
    assert trace.operation == "TEST_OP"
    assert "Step 1" in trace.logic_steps
    assert trace.impact_score == 0.8

def test_explain_item_cost():
    engine = BOQTraceEngine()
    explanation = engine.explain_item_cost("Test Item", 10.0, "sqft", 1000.0, 500.0, ["Rule A"])
    assert explanation["item"] == "Test Item"
    assert explanation["total_cost"] == 1500.0
    assert "Rule A" in explanation["reasoning_trace"]
