from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class RuleModel(BaseModel):
    rule_id: str
    code: str
    title: str
    description: str
    jurisdiction: str
    category: str
    subcategory: str
    conditions: Dict[str, Any]
    constraints: Dict[str, Any]
    recommendation: str
    severity: str # e.g., CRITICAL, WARNING, INFO
    source: str
    version: str
    tags: List[str]
    created_at: datetime = Field(default_factory=datetime.now)

    class Config:
        json_schema_extra = {
            "example": {
                "rule_id": "NBC_2016_4.2_CORRIDOR",
                "code": "4.2",
                "title": "Corridor Width",
                "description": "Minimum width for corridors in residential buildings.",
                "jurisdiction": "NBC",
                "category": "Architecture",
                "subcategory": "Circulation",
                "conditions": {"building_type": "residential", "occupancy_type": "high"},
                "constraints": {"min_width_mm": 1200},
                "recommendation": "Increase corridor width to 1200mm.",
                "severity": "CRITICAL",
                "source": "NBC 2016",
                "version": "1.0",
                "tags": ["corridor", "width", "safety"]
            }
        }
