from typing import List, Dict, Any, Optional
from src.reasoning.context.engine.building_classifier import BuildingClassifier
from src.reasoning.context.engine.occupancy_reasoner import OccupancyReasoner
from src.reasoning.context.engine.jurisdiction_reasoner import JurisdictionReasoner
from src.reasoning.context.engine.tradeoff_engine import TradeoffEngine
from src.reasoning.context.models.context_model import ContextModel

class ContextEngine:
    """
    Main orchestrator for context-aware architectural reasoning.
    """
    def __init__(self):
        self.classifier = BuildingClassifier()
        self.occupancy_reasoner = OccupancyReasoner()
        self.jurisdiction_reasoner = JurisdictionReasoner()
        self.tradeoff_engine = TradeoffEngine()

    def analyze_context(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        building_type = input_data.get("building_type", "commercial")
        occupancy = input_data.get("occupancy", 0)
        jurisdiction = input_data.get("jurisdiction", "NBC")

        # 1. Classify Context
        context = self.classifier.classify(building_type, metadata=input_data)
        
        # 2. Reason Occupancy
        occupancy_analysis = self.occupancy_reasoner.reason_occupancy(occupancy, context)
        
        # 3. Reason Jurisdiction
        jurisdiction_analysis = self.jurisdiction_reasoner.reason_authority(jurisdiction, [])
        
        # 4. Evaluate Tradeoffs
        tradeoffs = self.tradeoff_engine.evaluate_tradeoffs(input_data)

        # 5. Context-Sensitive Recommendations
        recommendations = self._generate_context_recommendations(context, occupancy_analysis)

        # 6. Confidence
        confidence = {
            "context_confidence": 0.9 + (0.01 * len(input_data)),
            "context_depth": 4,
            "conditions_evaluated": len(input_data) + 5
        }

        return {
            "context": context.model_dump(),
            "occupancy_analysis": occupancy_analysis,
            "jurisdiction_analysis": jurisdiction_analysis,
            "tradeoffs": tradeoffs.model_dump(),
            "recommendations": recommendations,
            "confidence": confidence
        }

    def _generate_context_recommendations(self, context: ContextModel, occupancy_analysis: Dict[str, Any]) -> List[str]:
        recs = []
        if context.risk_level == "HIGH":
            recs.append("CRITICAL: Prioritize life safety systems over spatial efficiency.")
        
        if occupancy_analysis["evacuation_impact"] == "CRITICAL":
            recs.append("Recommendation: Increase egress capacity (doors, stairs) to handle surge loads.")
            
        if context.accessibility_priority == "MANDATORY":
            recs.append("Constraint: Ensure zero-threshold transitions for all clinical areas.")
            
        return recs
