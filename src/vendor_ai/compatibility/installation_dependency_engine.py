from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class InstallationDependencyEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def check_installation_dependencies(self, products: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyzes dependencies and suggested sequencing for a list of products.
        """
        logic = []
        sequence = []
        conflicts = []

        # Categories for sequencing
        categories = [p.get("category", "").upper() for p in products]
        
        # Rule: Flooring before Furniture
        if "FLOORING" in categories and "FURNITURE" in categories:
            sequence.append("FLOORING -> FURNITURE")
            logic.append("Sequence detected: Flooring must be completed before furniture installation.")
        
        # Rule: Ceiling before Lighting trim
        if "CEILING" in categories and "LIGHTING" in categories:
            sequence.append("CEILING -> LIGHTING")
            logic.append("Sequence detected: False ceiling works must precede final lighting trim.")

        # Rule: Plumbing before Wall Finish (if internal)
        if "PLUMBING" in categories and "WALL_FINISH" in categories:
            sequence.append("PLUMBING -> WALL_FINISH")
            logic.append("Sequence detected: Internal plumbing must be tested before wall finishes.")

        # Impossible sequencing detection (Circular dependency or conflicting requirements)
        # Simplified example
        if "INTERNAL_WIRING" in categories and "WALL_PAINT" in categories:
            sequence.append("WIRING -> PAINT")
            
        trace = self.trace_engine.generate_trace(
            "INSTALLATION_DEPENDENCY_ANALYSIS",
            "MULTI_PRODUCT",
            logic
        )

        return {
            "suggested_sequence": sequence,
            "conflicts": conflicts,
            "logic": logic,
            "trace": trace
        }
