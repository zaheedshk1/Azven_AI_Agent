from typing import List, Dict, Any
from src.client_ai.memory.models.memory_models import ProjectHistory

class ProjectHistoryEngine:
    """Manages historical project records."""

    def add_project_record(self, history: List[ProjectHistory], new_record: ProjectHistory) -> List[ProjectHistory]:
        # Avoid duplicates
        if any(h.project_id == new_record.project_id for h in history):
            history = [h if h.project_id != new_record.project_id else new_record for h in history]
        else:
            history.append(new_record)
        return sorted(history, key=lambda x: x.timestamp)

    def summarize_history(self, history: List[ProjectHistory]) -> Dict[str, Any]:
        return {
            "total_projects": len(history),
            "total_accepted_recommendations": sum(len(h.accepted_recommendations) for h in history),
            "total_rejected_recommendations": sum(len(h.rejected_recommendations) for h in history),
            "timeline": [h.project_name for h in history]
        }
