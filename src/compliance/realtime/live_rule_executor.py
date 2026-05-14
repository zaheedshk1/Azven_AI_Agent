from typing import List, Dict, Any, Optional
from src.core.rule_engine.engine import RuleEngine
from src.core.contracts.types import VerdictResult
from .compliance_models import ComplianceViolation
import uuid

class LiveRuleExecutor:
    """
    Executes architectural rules in a live context.
    Wraps the core RuleEngine to provide real-time violation objects.
    """
    def __init__(self, rules_dir: str = "config/rules/architecture"):
        self.rule_engine = RuleEngine(rules_dir)

    def validate_room(self, session_id: str, room_data: Dict[str, Any], context: Dict[str, Any]) -> List[ComplianceViolation]:
        violations = []
        room_id = room_data.get("id", "UNKNOWN_ROOM")
        
        # 1. Map room data to rule elements
        # Example: room_data = {"width": 2500, "area": 12.5, "type": "BEDROOM"}
        
        # Merge room_data into context for condition matching
        merged_context = {**context, **room_data}
        
        checks = [
            ("room_width", room_data.get("width")),
            ("room_area", room_data.get("area")),
            ("ventilation_ratio", room_data.get("ventilation_ratio")),
            ("light_ratio", room_data.get("light_ratio")),
        ]
        
        for element, value in checks:
            if value is None: continue
            
            results = self.rule_engine.evaluate(element, value, merged_context)
            for res in results:
                if not res.is_allowed:
                    violations.append(self._create_violation(
                        session_id, room_id, element, value, res
                    ))
                    
        return violations

    def validate_circulation(self, session_id: str, circulation_data: Dict[str, Any], context: Dict[str, Any]) -> List[ComplianceViolation]:
        violations = []
        # Example: circulation_data = {"corridor_id": "C1", "width": 900}
        
        corridor_id = circulation_data.get("corridor_id", "UNKNOWN_CORRIDOR")
        width = circulation_data.get("width")
        
        if width is not None:
            results = self.rule_engine.evaluate("corridor_width", width, context)
            for res in results:
                if not res.is_allowed:
                    violations.append(self._create_violation(
                        session_id, corridor_id, "corridor_width", width, res
                    ))
                    
        return violations

    def _create_violation(self, session_id: str, element_id: str, element_type: str, value: Any, res: VerdictResult) -> ComplianceViolation:
        # Extract required value from reason if possible, or rule (simplified for Phase 23.3)
        return ComplianceViolation(
            violation_id=str(uuid.uuid4()),
            session_id=session_id,
            rule_id=res.applied_rules[0] if res.applied_rules else "UNKNOWN_RULE",
            severity="HIGH" if "FAIL" in res.reason else "MEDIUM",
            message=res.reason,
            affected_elements=[element_id],
            measured_value=value,
            required_value="SEE_CITATION", # In a real system, we'd extract this
            citation="NBC 2016",
            recommendation="Adjust geometry to meet minimum requirements."
        )
