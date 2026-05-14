from typing import List, Dict, Any
from .bim_coordination_engine import BIMCoordinationEngine
from ..models.coordination_models import BIMCoordinationResult

class BIMCoordinationOrchestrator:
    """
    High-level orchestrator for BIM coordination analysis.
    """
    def __init__(self):
        self.engine = BIMCoordinationEngine()

    def analyze_coordination(self, ifc_data: Dict[str, Any]) -> BIMCoordinationResult:
        return self.engine.run_coordination(ifc_data)
