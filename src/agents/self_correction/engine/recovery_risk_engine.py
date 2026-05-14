from typing import List
from ..models.correction_models import RecoveryWorkflow, RecoveryRisk

class RecoveryRiskEngine:
    """
    Detects risky correction chains and repeated retry loops.
    """
    def analyze_recovery_risks(self, workflow: RecoveryWorkflow) -> List[RecoveryRisk]:
        risks = []
        
        # 1. Repeated retry detection
        if workflow.retry_status and workflow.retry_status.current_attempt >= 2:
            risks.append(RecoveryRisk(
                risk_id="REPEATED_RETRY_LOOP",
                description="The system is in a repeated retry loop, potential unstable recovery.",
                severity="HIGH"
            ))
            
        # 2. Critical component recovery risk
        if "Fire" in workflow.failure_id or "Structural" in workflow.failure_id:
             risks.append(RecoveryRisk(
                risk_id="CRITICAL_SYSTEM_RECOVERY",
                description="Recovery involves a critical safety system. Manual verification is highly recommended.",
                severity="CRITICAL"
            ))
            
        return risks
