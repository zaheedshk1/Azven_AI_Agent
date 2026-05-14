import json
import os
from typing import List, Dict, Any, Optional
from src.reasoning.recommendation.models.recommendation_model import RecommendationModel

class RecommendationStore:
    """
    Persistent storage for generated recommendations history.
    """
    def __init__(self, storage_path: str = "src/knowledge/data/reasoning/recommendation_history.json"):
        self.storage_path = storage_path
        self.history: List[RecommendationModel] = []
        self.load()

    def load(self):
        if not os.path.exists(self.storage_path):
            self.history = []
            return
        
        try:
            with open(self.storage_path, 'r') as f:
                data = json.load(f)
                self.history = [RecommendationModel(**entry) for entry in data]
        except Exception as e:
            print(f"RecommendationStore: Error loading: {e}")
            self.history = []

    def save(self):
        os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
        with open(self.storage_path, 'w') as f:
            json.dump(
                [entry.model_dump() for entry in self.history],
                f,
                indent=2,
                default=str
            )

    def add_entry(self, entry: RecommendationModel):
        self.history.append(entry)
        self.save()

    def get_by_project(self, project_id: str) -> List[RecommendationModel]:
        return [e for e in self.history if e.project_id == project_id]
