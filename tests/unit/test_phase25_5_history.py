import pytest
from datetime import datetime
from src.client_ai.memory.engines.project_history_engine import ProjectHistoryEngine
from src.client_ai.memory.models.memory_models import ProjectHistory

def test_project_history():
    engine = ProjectHistoryEngine()
    history = []
    p1 = ProjectHistory(
        project_id="P1",
        project_name="Bachelor Pad",
        accepted_recommendations=["R1"],
        timestamp=datetime.now()
    )
    
    updated = engine.add_project_record(history, p1)
    assert len(updated) == 1
    
    summary = engine.summarize_history(updated)
    assert summary["total_projects"] == 1
    assert summary["total_accepted_recommendations"] == 1
