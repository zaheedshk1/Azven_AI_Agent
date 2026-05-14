import pytest
from src.client_ai.memory.engines.client_memory_reasoning_engine import ClientMemoryReasoningEngine
from src.client_ai.memory.models.memory_models import ClientMemoryProfile, StyleMemory, ProjectHistory
from datetime import datetime

def test_memory_reasoning():
    engine = ClientMemoryReasoningEngine()
    profile = ClientMemoryProfile(
        client_id="C1",
        style=StyleMemory(preferred_styles={"MODERN": 0.9}, luxury_inclination=0.8),
        history=[
            ProjectHistory(project_id="P1", project_name="H1", timestamp=datetime.now()),
            ProjectHistory(project_id="P2", project_name="H2", timestamp=datetime.now())
        ]
    )
    
    insights = engine.reason_about_preferences(profile)
    assert len(insights["key_insights"]) >= 2
    assert insights["confidence_scores"]["style"] > 0.6
