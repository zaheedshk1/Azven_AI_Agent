from abc import ABC, abstractmethod
from typing import List, Dict, Any
from ..models.ingestion_models import RawEntity, IngestionMetadata

class BaseParser(ABC):
    """
    Abstract base class for all architectural file parsers.
    """
    @abstractmethod
    def parse(self, file_path: str) -> List[RawEntity]:
        """Extracts raw entities from the file."""
        pass

    @abstractmethod
    def get_metadata(self, file_path: str) -> IngestionMetadata:
        """Extracts file-specific metadata."""
        pass

    def validate_file(self, file_path: str) -> bool:
        """Basic file validation."""
        import os
        return os.path.exists(file_path) and os.path.getsize(file_path) > 0
