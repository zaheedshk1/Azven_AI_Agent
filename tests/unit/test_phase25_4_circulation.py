import pytest
from src.client_ai.spatial.engine.lifestyle_zoning_engine import CirculationPreferenceEngine

def test_circulation_logic():
    engine = CirculationPreferenceEngine()
    
    # Luxury circulation
    circ_lux = engine.infer_circulation(["LUXURY_LIVING"], {})
    assert circ_lux["type"] == "LAYERED"
    assert circ_lux["formal_entry"] is True
    
    # Standard circulation
    circ_std = engine.infer_circulation(["MINIMAL"], {})
    assert circ_std["type"] == "DIRECT"
    assert circ_std["formal_entry"] is False

def test_priority_routes():
    engine = CirculationPreferenceEngine()
    circ = engine.infer_circulation(["SOCIAL"], {"has_elderly": True})
    assert len(circ["priority_routes"]) == 2
    assert any(r["importance"] == "CRITICAL" for r in circ["priority_routes"])
