import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
from src.knowledge.memory.models.memory_model import MemoryModel

class MemoryStore:
    """
    Persistent storage for architectural knowledge memory.
    """
    def __init__(self, storage_path: str = "src/knowledge/data/memory/memory_store.json"):
        self.storage_path = storage_path
        self.memory_entries: Dict[str, MemoryModel] = {}
        self.load()

    def load(self):
        """Loads memory entries from local storage."""
        if not os.path.exists(self.storage_path):
            self.memory_entries = {}
            return

        try:
            with open(self.storage_path, 'r') as f:
                data = json.load(f)
                self.memory_entries = {
                    mid: MemoryModel(**entry) for mid, entry in data.items()
                }
        except (json.JSONDecodeError, Exception) as e:
            print(f"MemoryStore: Error loading storage: {e}")
            self.memory_entries = {}

    def save(self):
        """Persists memory entries to local storage."""
        os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
        with open(self.storage_path, 'w') as f:
            json.dump(
                {mid: entry.dict() for mid, entry in self.memory_entries.items()},
                f, 
                indent=2,
                default=str
            )

    def add_entry(self, entry: MemoryModel):
        """Adds or updates a memory entry."""
        self.memory_entries[entry.memory_id] = entry
        self.save()

    def get_entry(self, memory_id: str) -> Optional[MemoryModel]:
        """Retrieves a memory entry by ID."""
        return self.memory_entries.get(memory_id)

    def list_entries(self) -> List[MemoryModel]:
        """Lists all memory entries."""
        return list(self.memory_entries.values())

    def delete_entry(self, memory_id: str):
        """Deletes a memory entry."""
        if memory_id in self.memory_entries:
            del self.memory_entries[memory_id]
            self.save()

    def get_by_checksum(self, checksum: str) -> Optional[MemoryModel]:
        """Finds an entry by checksum to detect duplicates."""
        for entry in self.memory_entries.values():
            if entry.checksum == checksum:
                return entry
        return None

    def backup(self):
        """Creates a backup of the current memory state."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{self.storage_path}.{timestamp}.bak"
        os.makedirs(os.path.dirname(backup_path), exist_ok=True)
        with open(backup_path, 'w') as f:
            json.dump(
                {mid: entry.dict() for mid, entry in self.memory_entries.items()},
                f,
                indent=2,
                default=str
            )
        return backup_path
