from dataclasses import dataclass, field
from typing import Dict, Any, Optional

@dataclass
class ProjectContext:
    project_name: str
    building_type: str # residential / commercial
    jurisdiction: str # NBC / UDCPR / LOCAL
    occupancy: Optional[int] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
            else:
                self.metadata[key] = value

    def to_dict(self) -> Dict[str, Any]:
        d = {
            "project_name": self.project_name,
            "building_type": self.building_type,
            "jurisdiction": self.jurisdiction,
            "occupancy": self.occupancy
        }
        d.update(self.metadata)
        return d

    def validate(self) -> bool:
        """Basic validation to ensure core context fields are present."""
        return all([self.building_type, self.jurisdiction])
