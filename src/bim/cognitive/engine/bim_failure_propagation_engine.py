from typing import List, Dict, Any
from ..models.cognitive_models import BIMFailurePropagation

class BIMFailurePropagationEngine:
    """
    Detects cascading failures across building systems.
    """
    def __init__(self):
        self.propagation_rules = [
            {
                "trigger": "NARROW_CORRIDOR",
                "chain": ["CIRCULATION_BOTTLENECK", "EGRESS_FAILURE", "SAFETY_VIOLATION"],
                "affected": ["CIRCULATION", "SAFETY"],
                "impact": "Emergency evacuation is compromised due to restricted width.",
                "severity": "CRITICAL"
            },
            {
                "trigger": "MEP_CLASH",
                "chain": ["ROUTING_FAILURE", "CEILING_CLEARANCE_REDUCTION", "ACCESSIBILITY_CONFLICT"],
                "affected": ["MEP", "ARCHITECTURE", "ACCESSIBILITY"],
                "impact": "HVAC routing forces lower ceilings, impacting accessibility.",
                "severity": "HIGH"
            },
            {
                "trigger": "INSUFFICIENT_STAIRS",
                "chain": ["VERTICAL_EGRESS_CONGESTION", "OCCUPANCY_OVERLOAD", "FIRE_SAFETY_RISK"],
                "affected": ["EGRESS", "FIRE_SAFETY"],
                "impact": "Vertical transportation cannot handle occupant load during emergencies.",
                "severity": "CRITICAL"
            }
        ]

    def analyze_propagation(self, failures: List[str]) -> List[BIMFailurePropagation]:
        propagations = []
        for failure in failures:
            for rule in self.propagation_rules:
                if failure.upper() in rule["trigger"] or rule["trigger"] in failure.upper():
                    propagations.append(BIMFailurePropagation(
                        root_cause=rule["trigger"],
                        propagation_chain=rule["chain"],
                        affected_systems=rule["affected"],
                        final_impact=rule["impact"],
                        severity=rule["severity"]
                    ))
        return propagations
