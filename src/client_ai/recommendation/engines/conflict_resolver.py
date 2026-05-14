from typing import List, Dict, Any
from ..models.recommendation_models import ClientRecommendation, RecommendationConflict, RecommendationPriority

class RequirementConflictResolver:
    def __init__(self):
        pass

    def resolve_conflicts(self, recommendations: List[ClientRecommendation], constraints: Dict[str, Any]) -> List[RecommendationConflict]:
        conflicts = []
        rec_ids = [r.id for r in recommendations]
        
        # 1. Openness vs Privacy
        if "SP_002" in rec_ids and constraints.get("high_privacy_need", False):
            conflicts.append(RecommendationConflict(
                recommendation_ids=["SP_002"],
                description="Visual partitioning in an open layout may not satisfy the high privacy requirement.",
                severity="MEDIUM",
                resolution_strategy="Use switchable smart glass or heavy acoustic curtains for temporary full privacy."
            ))
            
        # 2. Luxury vs Budget
        if constraints.get("budget_tier") == "ECONOMY" and any(r.id in ["LS_001", "EM_003"] for r in recommendations):
            conflicts.append(RecommendationConflict(
                recommendation_ids=["LS_001", "EM_003"],
                description="High-end acoustic and symmetrical treatments might exceed Economy budget.",
                severity="HIGH",
                resolution_strategy="Focus luxury elements only in the main living wall; use paint effects for symmetry elsewhere."
            ))
            
        return conflicts
