from typing import List, Dict, Any, Optional
from src.builder_ai.models.builder_models import TradeType, LaborCategory, SiteActivity, ExecutionPhase, ConstructionTrace
from src.builder_ai.ontology.construction_ontology import ConstructionOntology
import uuid

class TradeClassificationEngine:
    def classify_activity(self, activity_name: str) -> TradeType:
        """Classifies a construction activity into a trade."""
        normalized_name = activity_name.lower().replace("_", " ")
        for trade, activities in ConstructionOntology.TRADES.items():
            normalized_activities = [act.replace("_", " ") for act in activities]
            if any(act in normalized_name for act in normalized_activities) or trade.lower() in normalized_name:
                return TradeType(trade)
        return TradeType.CIVIL

class LaborSemanticEngine:
    def infer_labor_requirements(self, activity: str, complexity: str = "MEDIUM") -> Dict[LaborCategory, int]:
        """Infers workforce requirements based on activity type and complexity."""
        # Simple heuristic mapping
        labor = {LaborCategory.HELPER: 2}
        if complexity == "HIGH":
            labor[LaborCategory.SKILLED] = 2
            labor[LaborCategory.SUPERVISOR] = 1
        else:
            labor[LaborCategory.SKILLED] = 1
            
        return labor

class DependencySemanticEngine:
    def identify_dependencies(self, activities: List[str]) -> List[Dict[str, Any]]:
        """Identifies execution dependencies between activities."""
        dependencies = []
        for act in activities:
            prereqs = ConstructionOntology.DEPENDENCIES.get(act.lower(), [])
            if prereqs:
                dependencies.append({
                    "activity": act,
                    "prerequisites": prereqs,
                    "dependency_type": "FS"
                })
        return dependencies

class ConstructionTraceEngine:
    def generate_trace(self, action: str, subject_id: str, logic: List[str], trades: List[TradeType]) -> ConstructionTrace:
        """Generates explainable traces for construction decisions."""
        return ConstructionTrace(
            id=f"EXEC_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            subject_id=subject_id,
            logic_chain=logic,
            involved_trades=trades
        )
