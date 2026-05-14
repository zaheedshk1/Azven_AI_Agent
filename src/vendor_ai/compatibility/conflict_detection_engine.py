from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class ConflictDetectionEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def detect_conflicts(self, products: List[Dict[str, Any]], context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Detects conflicts across various dimensions.
        """
        conflicts = []
        logic = []
        
        # 1. Budget Conflicts
        target_budget = context.get("budget", 0)
        total_cost = sum(p.get("cost", 0) for p in products)
        if total_cost > target_budget:
            conflicts.append({
                "type": "BUDGET",
                "severity": "HIGH",
                "reason": f"Total cost ({total_cost}) exceeds budget ({target_budget})."
            })
            logic.append("Budget conflict detected.")

        # 2. Style Conflicts
        styles = [p.get("style", "").upper() for p in products]
        if "INDUSTRIAL" in styles and "CLASSIC" in styles:
            conflicts.append({
                "type": "STYLE",
                "severity": "MEDIUM",
                "reason": "Style clash between Industrial and Classic products."
            })
            logic.append("Style conflict detected.")

        # 3. Environmental Conflicts
        env_type = context.get("environment_type", "").upper()
        for p in products:
            if env_type == "WET_AREA" and p.get("moisture_sensitivity") == "HIGH":
                conflicts.append({
                    "type": "ENVIRONMENTAL",
                    "severity": "CRITICAL",
                    "reason": f"Moisture-sensitive product {p.get('name')} in WET_AREA."
                })
                logic.append(f"Environmental conflict detected for {p.get('name')}.")

        # 4. Durability Conflicts
        usage_tier = context.get("usage_tier", "").upper()
        if usage_tier == "COMMERCIAL":
            for p in products:
                if p.get("durability") == "LOW":
                    conflicts.append({
                        "type": "DURABILITY",
                        "severity": "HIGH",
                        "reason": f"Low durability product {p.get('name')} in commercial context."
                    })
                    logic.append(f"Durability conflict detected for {p.get('name')}.")

        trace = self.trace_engine.generate_trace(
            "CONFLICT_DETECTION",
            "MULTI_PRODUCT",
            logic
        )

        return {
            "conflicts": conflicts,
            "has_critical_conflicts": any(c["severity"] == "CRITICAL" for c in conflicts),
            "logic": logic,
            "trace": trace
        }
