from typing import Dict, Any
from .bim_cognitive_engine import BIMCognitiveEngine
from ..models.cognitive_models import BIMCognitiveRequest, BIMCognitiveResult

class BIMCognitiveOrchestrator:
    """
    Orchestrates the BIM cognitive reasoning process for API consumption.
    """
    def __init__(self):
        self.engine = BIMCognitiveEngine()

    def analyze_cognitive(self, request: BIMCognitiveRequest) -> BIMCognitiveResult:
        context = request.project_context or {}
        # Ensure some defaults if missing
        if "occupancy" not in context: context["occupancy"] = "RESIDENTIAL"
        if "floors" not in context: context["floors"] = 1
        if "violations" not in context: context["violations"] = []
        
        return self.engine.analyze(request.ifc_data, context)
        
    def get_status(self) -> Dict[str, Any]:
        return {
            "status": "BIM Cognitive Reasoning Engine Active",
            "capabilities": [
                "System Dependency Reasoning",
                "Failure Propagation Reasoning",
                "Building-Wide Risk Intelligence",
                "Occupancy Intelligence",
                "Operational Building Intelligence",
                "Semantic Building Understanding"
            ],
            "version": "1.0.0"
        }
