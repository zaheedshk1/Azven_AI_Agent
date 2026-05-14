import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime
from src.reasoning.explainability.models.audit_model import AuditLog

class AuditEngine:
    """
    Records and retrieves audit logs for AI decisions.
    """
    
    def __init__(self):
        self.logs: List[AuditLog] = []

    def log_decision(self, 
                    action: str, 
                    modules: List[str], 
                    path: List[str], 
                    confidence: float,
                    project_id: Optional[str] = None,
                    metadata: Dict[str, Any] = None) -> AuditLog:
        """
        Creates and stores an audit log.
        """
        log = AuditLog(
            audit_id=f"AUDIT-{str(uuid.uuid4())[:8]}",
            project_id=project_id,
            timestamp=datetime.now(),
            action=action,
            modules_activated=modules,
            decision_path=path,
            confidence_score=confidence,
            metadata=metadata or {}
        )
        self.logs.append(log)
        return log

    def get_audit_trail(self, project_id: str) -> List[AuditLog]:
        """
        Retrieves all audit logs for a specific project.
        """
        return [log for log in self.logs if log.project_id == project_id]
