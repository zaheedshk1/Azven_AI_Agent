import pytest
from src.core.session.manager import SessionManager

def test_session_lifecycle():
    manager = SessionManager()
    sid = "test_s"
    
    # Create
    session = manager.get_or_create_session(sid)
    assert session.session_id == sid
    assert session.turn_count == 0
    
    # Update
    manager.update_session(sid, domain="legal", params={"notice_period_days": 15})
    session = manager.get_or_create_session(sid)
    assert session.domain == "legal"
    assert session.parameters["notice_period_days"] == 15
    assert session.turn_count == 1
    
    # Next question
    q = manager.get_next_question(["contract_type"])
    assert "type of contract" in q
    
    # Clear
    manager.clear_session(sid)
    assert sid not in manager.sessions
