from fastapi import WebSocket
from typing import List, Dict, Any, Set
import logging
import json

logger = logging.getLogger("business_ws")

class BusinessWebSocketManager:
    """Manages business-related websocket connections and broadcasts."""
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.add(websocket)
        logger.info(f"Business Client connected. Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        logger.info(f"Business Client disconnected. Total: {len(self.active_connections)}")

    async def broadcast(self, message: Dict[str, Any]):
        """Broadcasts a business event to all connected clients."""
        if not self.active_connections:
            return
            
        message_json = json.dumps(message)
        disconnected = set()
        
        for connection in self.active_connections:
            try:
                await connection.send_text(message_json)
            except Exception as e:
                logger.error(f"Error broadcasting to business client: {e}")
                disconnected.add(connection)
        
        for conn in disconnected:
            self.active_connections.remove(conn)

# Global manager instance
business_ws_manager = BusinessWebSocketManager()
