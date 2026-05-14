from typing import List, Dict, Any

class TransparencyEngine:
    """
    Exposes the internal state and logic layers of the reasoning process.
    """
    
    def get_decision_transparency(self, decision_context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Returns a structured transparency report for a decision.
        """
        return {
            "transparency_report": {
                "active_rules": decision_context.get("rules", []),
                "knowledge_context": decision_context.get("kb_context", {}),
                "logic_layers": [
                    "Input Parsing",
                    "Rule Retrieval",
                    "Constraint Satisfaction",
                    "Conflict Resolution",
                    "Output Generation"
                ],
                "safety_filters_applied": decision_context.get("safety_filters", True),
                "assumptions": decision_context.get("assumptions", [])
            }
        }

    def visualize_reasoning_flow(self, trace_chain: List[str]) -> Dict[str, Any]:
        """
        Converts a flat trace chain into a hierarchical visualization structure.
        """
        # Simple tree structure for visualization
        flow = {"name": "Decision Flow", "children": []}
        current_level = flow["children"]
        
        for step in trace_chain:
            node = {"name": step, "children": []}
            current_level.append(node)
            current_level = node["children"]
            
        return flow
