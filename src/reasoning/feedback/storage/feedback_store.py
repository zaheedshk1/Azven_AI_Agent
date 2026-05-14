import json
import os
from typing import List, Dict, Any, Optional
from src.reasoning.feedback.models.feedback_model import FeedbackModel

class FeedbackStore:
    """
    Persistent storage for historical feedback and outcomes.
    """
    def __init__(self, storage_path: str = "src/knowledge/data/reasoning/feedback_store.json"):
        self.storage_path = storage_path
        self.feedback_entries: List[FeedbackModel] = []
        self.load()

    def load(self):
        if not os.path.exists(self.storage_path):
            self.feedback_entries = []
            return
        
        try:
            with open(self.storage_path, 'r') as f:
                data = json.load(f)
                self.feedback_entries = [FeedbackModel(**entry) for entry in data]
        except Exception as e:
            print(f"FeedbackStore: Error loading: {e}")
            self.feedback_entries = []

    def save(self):
        os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
        with open(self.storage_path, 'w') as f:
            json.dump(
                [entry.model_dump() for entry in self.feedback_entries],
                f,
                indent=2,
                default=str
            )

    def add_feedback(self, entry: FeedbackModel):
        self.feedback_entries.append(entry)
        self.save()

    def get_by_project(self, project_id: str) -> List[FeedbackModel]:
        return [e for e in self.feedback_entries if e.project_id == project_id]

    def list_all(self) -> List[FeedbackModel]:
        return self.feedback_entries
