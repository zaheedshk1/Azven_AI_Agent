import os
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..models.memory_models import MemoryRecord, MemoryCategory

class MemoryStore:
    """
    Deterministic file-based persistent storage for memory records.
    """
    def __init__(self, storage_dir: str = "data/memory"):
        self.storage_dir = storage_dir
        os.makedirs(self.storage_dir, exist_ok=True)

    def _get_file_path(self, category: MemoryCategory) -> str:
        return os.path.join(self.storage_dir, f"{category.lower()}.json")

    def save_record(self, record: MemoryRecord):
        file_path = self._get_file_path(record.category)
        records = self.load_records(record.category)
        records.append(record.model_dump())
        
        with open(file_path, "w") as f:
            json.dump(records, f, indent=2, default=str)

    def load_records(self, category: MemoryCategory) -> List[Dict[str, Any]]:
        file_path = self._get_file_path(category)
        if not os.path.exists(file_path):
            return []
        try:
            with open(file_path, "r") as f:
                return json.load(f)
        except:
            return []

    def clear_category(self, category: MemoryCategory):
        file_path = self._get_file_path(category)
        if os.path.exists(file_path):
            os.remove(file_path)
