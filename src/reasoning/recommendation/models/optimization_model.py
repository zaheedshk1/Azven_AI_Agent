from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class OptimizationModel(BaseModel):
    optimization_id: str
    target_area: str
    proposed_improvement: str
    expected_benefit: str
    spatial_efficiency_gain: Optional[float] = None
