import uuid
from typing import List, Dict, Any, Optional
from src.reasoning.conflicts.models.conflict_model import ConflictResolutionModel
from src.reasoning.conflicts.engine.arbitration_engine import ArbitrationEngine
from src.reasoning.conflicts.engine.compromise_engine import CompromiseEngine
from src.reasoning.conflicts.engine.jurisdiction_conflict import JurisdictionConflictEngine
from src.reasoning.conflicts.engine.tradeoff_resolver import TradeoffResolver

class ConflictEngine:
    """
    Main orchestrator for architectural conflict resolution and arbitration.
    """
    def __init__(self):
        self.arbitration_engine = ArbitrationEngine()
        self.compromise_engine = CompromiseEngine()
        self.jurisdiction_engine = JurisdictionConflictEngine()
        self.tradeoff_resolver = TradeoffResolver()

    def resolve_rule_conflict(self, rule_a: Dict[str, Any], rule_b: Dict[str, Any]) -> ConflictResolutionModel:
        jur_a = rule_a.get("jurisdiction", "NBC")
        jur_b = rule_b.get("jurisdiction", "NBC")
        id_a = rule_a.get("rule_id", "A")
        id_b = rule_b.get("rule_id", "B")

        # 1. Check Jurisdiction Overlap
        overlap = self.jurisdiction_engine.resolve_overlap(jur_a, jur_b, id_a, id_b)
        
        return ConflictResolutionModel(
            conflict_id=str(uuid.uuid4()),
            rule_a=id_a,
            rule_b=id_b,
            nature="JURISDICTION_OVERLAP",
            winner=overlap["winning_rule_id"],
            precedence_reason=overlap["precedence_logic"],
            resolution_strategy="JURISDICTION_PRIORITY"
        )

    def arbitrate_priorities(self, priorities: List[str]) -> Dict[str, Any]:
        result = self.arbitration_engine.arbitrate(priorities)
        return result.model_dump()

    def resolve_tradeoff(self, parameter: str, options: List[float], priorities: List[str]) -> Dict[str, Any]:
        return self.tradeoff_resolver.resolve_spatial_conflict(parameter, options, priorities)

    def get_resolution_status(self) -> Dict[str, Any]:
        return {
            "resolution_confidence": 0.94,
            "engine_status": "OPERATIONAL",
            "priority_levels": len(self.arbitration_engine.PRIORITIES)
        }
