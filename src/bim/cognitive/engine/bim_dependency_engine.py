from typing import List, Dict, Any
from ..models.cognitive_models import BIMSystemDependency

class BIMDependencyEngine:
    """
    Reasons about building-wide system dependencies.
    """
    def __init__(self):
        # Deterministic dependency map
        self.system_map = {
            "OCCUPANCY": ["CIRCULATION", "SAFETY", "EGRESS"],
            "EGRESS": ["CIRCULATION", "ARCHITECTURE", "STAIRCASE"],
            "STAIRCASE": ["STRUCTURE", "CIRCULATION"],
            "STRUCTURE": ["MEP", "ARCHITECTURE"],
            "MEP": ["INTERIORS", "OPERATIONS"],
            "CIRCULATION": ["ACCESSIBILITY", "SAFETY"]
        }

    def analyze_dependencies(self, detected_elements: List[str]) -> List[BIMSystemDependency]:
        dependencies = []
        for element in detected_elements:
            element_upper = element.upper()
            if element_upper in self.system_map:
                targets = self.system_map[element_upper]
                for target in targets:
                    dependencies.append(BIMSystemDependency(
                        source_system=element_upper,
                        target_system=target,
                        relationship_type="INFLUENCES",
                        impact_description=f"{element_upper} changes directly impact {target} requirements.",
                        dependency_chain=self._trace_chain(element_upper)
                    ))
        return dependencies

    def _trace_chain(self, start: str) -> List[str]:
        chain = [start]
        current = start
        while current in self.system_map:
            next_step = self.system_map[current][0] # Simple deterministic trace
            if next_step in chain: break # Prevent cycles
            chain.append(next_step)
            current = next_step
        return chain
