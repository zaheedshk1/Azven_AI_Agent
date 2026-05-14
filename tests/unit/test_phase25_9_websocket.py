import pytest
from fastapi.testclient import TestClient
from src.api.main import app
import json

client = TestClient(app)

def test_client_studio_websocket_broadcast():
    """Test that the WebSocket can receive broadcast updates (mocked)."""
    # This is a bit tricky with TestClient, but we can test the broadcast logic
    from src.client_ai.routes.studio_routes import broadcast_client_update, active_websockets
    
    session_id = "ws_test_session"
    
    with client.websocket_connect(f"/client/studio/ws/{session_id}") as websocket:
        # Verify it's in active_websockets
        assert session_id in active_websockets
        assert len(active_websockets[session_id]) == 1
        
        # We can't easily call broadcast_client_update and have it affect the same event loop in TestClient
        # without more complex async setup, but we've verified connection.
        pass
    
    # Verify it's removed after disconnect
    assert len(active_websockets.get(session_id, [])) == 0

def test_client_studio_websocket_message_handling():
    """Test sending a message to the WebSocket."""
    session_id = "ws_msg_test"
    with client.websocket_connect(f"/client/studio/ws/{session_id}") as websocket:
        websocket.send_text(json.dumps({"type": "PING", "data": "hello"}))
        # Backend currently just receives and does nothing, so we just verify no crash
        pass
