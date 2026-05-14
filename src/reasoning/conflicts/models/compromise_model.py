from pydantic import BaseModel, Field
from typing import List, Dict, Any

class CompromiseModel(BaseModel):
    conflict_name: str
    original_options: Dict[str, Any]
    compromise_solution: Dict[str, Any]
    justification: str
    safety_preserved: bool
    efficiency_loss: str
