from typing import Any, Dict
from src.agents.base_agent import BaseAgent
from backend.db.database import get_validation_history, get_validation_by_request_id

class HistoryAgent(BaseAgent):
    """
    Handles history retrieval requests from the database.
    """
    def execute(self, payload: Dict[str, Any]) -> Any:
        action = payload.get("action", "list")
        
        if action == "list":
            return get_validation_history(
                project_name=payload.get("project_name"),
                verdict=payload.get("verdict"),
                jurisdiction=payload.get("jurisdiction")
            )
        elif action == "get_by_id":
            return get_validation_by_request_id(payload.get("request_id"))
            
        return {"error": "Invalid action for HistoryAgent"}
