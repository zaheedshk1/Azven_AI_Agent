from typing import List, Dict, Any
from .compliance_models import ComplianceViolation
from src.reasoning.engine.trace_engine import TraceEngine

class ComplianceTraceGenerator:
    """
    Generates detailed reasoning traces for architectural compliance violations.
    Integrates with the symbolic reasoning layer.
    """
    def __init__(self):
        self.trace_engine = TraceEngine()

    def generate_violation_trace(self, violation: ComplianceViolation) -> Dict[str, Any]:
        """
        Creates a trace object that explains the logic behind a violation.
        """
        trace = self.trace_engine.generate_trace(
            input_keys=[f"MEASURED_{violation.measured_value}"],
            activated_rules=[violation.rule_id],
            result_status="FAIL"
        )
        
        return {
            "violation_id": violation.violation_id,
            "rule_id": violation.rule_id,
            "decision_chain": trace.decision_chain,
            "reasoning": f"Element {violation.affected_elements[0]} failed rule {violation.rule_id}. "
                         f"Measured: {violation.measured_value}, Required: {violation.required_value}."
        }
