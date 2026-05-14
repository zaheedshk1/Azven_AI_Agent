import uuid
from typing import Dict, Any, List, Optional
from ..models.correction_models import FailureEvent, FailureType, FailureSeverity

class FailureDetector:
    """
    Detects workflow and agent failures deterministically.
    """
    def detect_failure(self, component: str, result: Dict[str, Any]) -> Optional[FailureEvent]:
        # Check for explicit errors in result
        if "error" in result:
            error_data = result["error"]
            description = str(error_data)
            
            f_type = FailureType.AGENT_CRASH
            severity = FailureSeverity.MEDIUM
            
            if "dependency" in description.lower():
                f_type = FailureType.DEPENDENCY_ERROR
                severity = FailureSeverity.HIGH
            elif "missing" in description.lower() or "data" in description.lower():
                f_type = FailureType.DATA_MISSING
                severity = FailureSeverity.MEDIUM
            elif "circular" in description.lower():
                f_type = FailureType.DEPENDENCY_ERROR
                severity = FailureSeverity.HIGH
                
            return FailureEvent(
                failure_id=f"FAIL_{uuid.uuid4().hex[:8]}",
                failure_type=f_type,
                severity=severity,
                description=description,
                source_component=component,
                metadata=result
            )
            
        # Check for FAILED_TASK in traces
        if "trace" in result:
            steps = result["trace"].get("steps", [])
            for step in steps:
                if step.get("action") == "FAILED_TASK":
                    return FailureEvent(
                        failure_id=f"FAIL_{uuid.uuid4().hex[:8]}",
                        failure_type=FailureType.AGENT_CRASH,
                        severity=FailureSeverity.HIGH,
                        description=step.get("details", {}).get("error", "Unknown agent failure"),
                        source_component=step.get("agent_id", component),
                        metadata=step
                    )
                    
        return None
