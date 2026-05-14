from pydantic import BaseModel, Field
from typing import List, Dict, Any

class FixModel(BaseModel):
    fix_id: str
    issue: str
    parameter: str
    current_value: Any
    target_value: Any
    unit: str
    precedence: str
    source_rule: str
