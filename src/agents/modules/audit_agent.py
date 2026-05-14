from typing import Any, Dict
from src.agents.base_agent import BaseAgent
from backend.db.database import insert_validation_record
from backend.logs.logger import log_validation

class AuditAgent(BaseAgent):
    """
    Handles logging, persistence, and auditing of validation records.
    """
    def execute(self, payload: Dict[str, Any]) -> Any:
        # DB Persistence
        insert_validation_record(payload.get("db_record", {}))
        
        # JSON Logging
        log_validation(payload.get("log_record", {}))
        
        return {"status": "success", "message": "Audit completed"}
