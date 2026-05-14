import pytest
from src.interior_ai.scoring.luxury_score_engine import LuxuryScoreEngine
from src.interior_ai.scoring.comfort_score_engine import ComfortScoreEngine
from src.interior_ai.scoring.openness_score_engine import OpennessScoreEngine
from src.interior_ai.scoring.ambience_score_engine import AmbienceScoreEngine
from src.interior_ai.models.boq_models import BudgetTier
from .test_phase24_8_helpers import create_mock_room_state

def test_luxury_scoring():
    engine = LuxuryScoreEngine()
    room = create_mock_room_state(materials=["MARBLE", "VENEER"])
    room.metadata["lighting"]["has_cove"] = True
    
    score = engine.calculate_score(room, BudgetTier.PREMIUM)
    assert score >= 55
    
    score_ultra = engine.calculate_score(room, BudgetTier.ULTRA_LUXURY)
    assert score_ultra > score

def test_comfort_scoring():
    engine = ComfortScoreEngine()
    room = create_mock_room_state(area=10.0) # Small room
    # Add many items to make it crowded
    for i in range(10):
        room.layout.items.append(room.layout.items[0])
        
    score = engine.calculate_score(room)
    assert score <= 50 # Crowded

def test_openness_scoring():
    engine = OpennessScoreEngine()
    room = create_mock_room_state()
    room.metadata["blocked_openings"] = True
    
    score = engine.calculate_score(room)
    assert score < 50
    
    room.metadata["blocked_openings"] = False
    room.metadata["min_path_width_mm"] = 1200
    score_open = engine.calculate_score(room)
    assert score_open > score

def test_ambience_scoring():
    engine = AmbienceScoreEngine()
    room = create_mock_room_state()
    room.metadata["lighting"]["has_task"] = True
    room.metadata["lighting"]["has_accent"] = True
    
    score = engine.calculate_score(room)
    assert score >= 80
