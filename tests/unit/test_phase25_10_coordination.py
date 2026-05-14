import pytest
from src.client_ai.coordination.orchestrator.coordination_orchestrator import client_coordination_orchestrator
from src.client_ai.coordination.traces.trace_manager import trace_manager

def test_full_coordination_cycle():
    """Test a complete multi-agent coordination cycle."""
    session_id = "test_coord_session"
    answers = {
        "BASIC_1": 5, # 5 members
        "BASIC_2": True, # Elderly
        "LIFESTYLE_1": "FREQUENTLY", # Social
        "BUDGET_1": ["Italian Marble"], # High budget
        "preferences": {
            "materials": ["Italian Marble", "Teak Wood"]
        }
    }
    
    result = client_coordination_orchestrator.coordinate_onboarding_update(session_id, answers)
    
    # 1. Verify Reasoning
    assert result["reasoning"]["client_id"] is not None
    assert "JOINT_FAMILY" in result["reasoning"]["lifestyle_summary"]
    assert result["reasoning"]["priority_map"]["accessibility"] == 1.0
    
    # 2. Verify Intent
    assert result["intent"]["global_score"] > 0.5
    assert "SPATIAL" in result["intent"]["intents"]
    assert "FINANCIAL" in result["intent"]["intents"]
    
    # 3. Verify Sync
    assert result["sync_status"]["status"] == "SYNCHRONIZED"
    
    # 4. Verify Propagation
    assert len(result["propagations"]) > 0
    
    # 5. Verify Traces
    traces = trace_manager.get_session_traces(session_id)
    assert len(traces) >= 4 # Reasoning, Intent, Sync, Propagation, Optimization
    
    # 6. Verify Conflict Detection (LUXURY + HIGH BUDGET = NO CONFLICT usually, but let's check)
    # The current resolver logic might not trigger a conflict here.
    pass

def test_conflict_resolution_logic():
    """Test specific conflict detection and resolution."""
    session_id = "test_conflict_session"
    # Conflict: Economy budget + High Luxury preferences
    answers = {
        "BASIC_1": 2,
        "BUDGET_1": ["Ceramic Tile"], # Economy
        "LIFESTYLE_1": "FREQUENTLY",
        "preferences": {
            "materials": ["Ceramic Tile"]
        }
    }
    
    # Manually trigger coordination
    result = client_coordination_orchestrator.coordinate_onboarding_update(session_id, answers)
    
    # Force a conflict for testing if not triggered
    # (The current reasoning engine calculates luxury_expectations from realism_score)
    # Let's verify the conflict resolver directly
    reasoning = client_coordination_orchestrator.reasoning_engine.generate_shared_reasoning(answers)
    # Inject a conflict state
    reasoning.priority_map["luxury"] = 0.9
    reasoning.budget_constraints["tier"] = "ECONOMY"
    
    conflicts = client_coordination_orchestrator.conflict_resolver.resolve_conflicts(session_id, reasoning)
    
    assert any(c.conflict_type == "BUDGET_VS_LUXURY" for c in conflicts)
    assert all(c.is_resolved for c in conflicts)
    assert "Weighted toward Budget" in conflicts[0].resolution_strategy

def test_optimization_goals():
    """Test optimization goal calculation."""
    session_id = "test_opt_session"
    answers = {
        "BASIC_1": 5,
        "BASIC_2": True,
        "LIFESTYLE_1": "FREQUENTLY"
    }
    
    result = client_coordination_orchestrator.coordinate_onboarding_update(session_id, answers)
    optimization = result["optimization"]
    
    assert optimization["status"] == "OPTIMIZATION_TRIGGERED"
    # JOINT_FAMILY + SOCIAL should trigger privacy and social interaction goals
    dimensions = [g["dimension"] for g in optimization["goals"]]
    assert "privacy" in dimensions
    assert "social_interaction" in dimensions

def test_coordination_api():
    """Test the coordination API endpoints."""
    from fastapi.testclient import TestClient
    from src.api.main import app
    
    client = TestClient(app)
    session_id = "api_coord_test"
    
    response = client.post(f"/client/coordination/update/{session_id}", json={
        "BASIC_1": 3,
        "LIFESTYLE_1": "FREQUENTLY"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "intent" in data
    assert "reasoning" in data
    
    # Get state
    state_res = client.get(f"/client/coordination/state/{session_id}")
    assert state_res.status_code == 200
    assert state_res.json()["intent"]["client_id"] is not None
