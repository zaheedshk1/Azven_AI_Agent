import pytest
from src.client_ai.spatial.engine.room_sizing_engine import AdjacencyEngine

def test_adjacency_inference():
    engine = AdjacencyEngine()
    intents = ["SOCIAL"]
    family = {"has_elderly": True}
    
    adj = engine.infer_adjacencies(intents, family)
    
    assert any(a["room_a"] == "KITCHEN" and a["room_b"] == "DINING" for a in adj)
    assert any(a["room_a"] == "ELDERLY_BEDROOM" for a in adj)
    assert any(a["room_a"] == "GUEST_LOUNGE" for a in adj)

def test_base_adjacencies():
    engine = AdjacencyEngine()
    adj = engine.infer_adjacencies([], {})
    assert len(adj) == 2
    assert adj[0]["strength"] == "MANDATORY"
