from typing import List, Dict, Any, Optional
import uuid

class FixGenerator:
    """
    Generates deterministic architectural fixes based on rule failures.
    """
    @staticmethod
    def generate_fix(issue: str, parameter: str, current_val: Any, target_val: Any, rule_id: str) -> Dict[str, Any]:
        return {
            "fix_id": str(uuid.uuid4()),
            "action": f"Increase {parameter} from {current_val} to minimum {target_val}.",
            "reason": f"Required by code standard {rule_id}",
            "priority": "HIGH",
            "parameter": parameter,
            "target_value": target_val
        }
