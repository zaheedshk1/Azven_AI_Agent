from typing import List, Dict, Any, Optional
from src.reasoning.feedback.storage.feedback_store import FeedbackStore

class CorrectionEngine:
    """
    Tracks and analyzes human corrections and overrides.
    """
    def __init__(self, store: Optional[FeedbackStore] = None):
        self.store = store or FeedbackStore()

    def analyze_overrides(self) -> List[Dict[str, Any]]:
        overrides = [e for e in self.store.list_all() if e.human_override]
        patterns = []
        
        # Group by issue type
        issue_groups = {}
        for o in overrides:
            if o.issue_type not in issue_groups:
                issue_groups[o.issue_type] = []
            issue_groups[o.issue_type].append(o)
            
        for issue_type, entries in issue_groups.items():
            patterns.append({
                "issue_type": issue_type,
                "correction_frequency": len(entries),
                "alternative_strategies": list(set(e.alternative_action for e in entries if e.alternative_action))
            })
            
        return patterns
