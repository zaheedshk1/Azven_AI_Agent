from typing import List, Dict, Any, Optional
from src.knowledge.validation.models.validation_model import ValidationIssue
from src.knowledge.graph.engine.semantic_engine import SemanticEngine

class ConsistencyScanner:
    """
    Scans the knowledge base for structural inconsistencies.
    """
    def __init__(self, entries: List[Any], semantic_engine: Optional[SemanticEngine] = None):
        self.entries = entries
        self.semantic_engine = semantic_engine or SemanticEngine()

    def scan_consistency(self) -> List[ValidationIssue]:
        issues = []
        
        # 1. Broken Graph References in Memory
        for entry in self.entries:
            is_dict = isinstance(entry, dict)
            mid = entry.get('memory_id') if is_dict else getattr(entry, 'memory_id', None)
            graph_refs = entry.get('graph_refs', []) if is_dict else getattr(entry, 'graph_refs', [])
            
            for ref in graph_refs:
                if ref not in self.semantic_engine.nodes:
                    issues.append(ValidationIssue(
                        issue_type="INCONSISTENT",
                        target_id=str(mid),
                        severity="MEDIUM",
                        description=f"Memory entry refers to non-existent graph node: {ref}",
                        suggested_action="Fix the graph reference or create the missing node."
                    ))

        # 2. Orphan Graph Nodes (No associated memory entry)
        memory_graph_refs = set()
        for entry in self.entries:
            is_dict = isinstance(entry, dict)
            refs = entry.get('graph_refs', []) if is_dict else getattr(entry, 'graph_refs', [])
            memory_graph_refs.update(refs)
            
        for node_id in self.semantic_engine.nodes:
            if node_id not in memory_graph_refs:
                issues.append(ValidationIssue(
                    issue_type="INCONSISTENT",
                    target_id=node_id,
                    severity="LOW",
                    description=f"Graph node '{node_id}' is an orphan (not referenced in memory).",
                    suggested_action="Link this node to a memory entry or remove if redundant."
                ))

        return issues
