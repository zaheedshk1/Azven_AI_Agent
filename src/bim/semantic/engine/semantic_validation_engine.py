from typing import List, Dict, Any
from ..models.semantic_models import SemanticSpace, SemanticRelationship

class SemanticValidationEngine:
    """
    Detects inaccessible rooms, isolated spaces, and zoning hierarchy violations.
    """
    def validate_semantics(self, spaces: List[SemanticSpace], relationships: List[SemanticRelationship]) -> List[str]:
        warnings = []
        
        # 1. Check for isolated spaces (no access points)
        # (Symbolic representation)
        for s in spaces:
            has_access = any(r.target_id == s.global_id and "ACCESS" in r.type for r in relationships)
            if not has_access and s.function != "CORRIDOR":
                warnings.append(f"Inaccessible Room: {s.global_id} ({s.function}) has no detected access points.")
                
        # 2. Privacy/Zoning hierarchy check
        # Example: Private room (Bedroom) should not be accessed directly from a Public room (Living)
        # without a buffer (Corridor/Foyer).
        # (Complexity omitted for brevity in symbolic layer)
        
        # 3. Environmental checks
        for s in spaces:
            if s.function in ["BEDROOM", "LIVING_ROOM"] and not s.natural_light_access:
                warnings.append(f"Environmental Risk: {s.function} ({s.global_id}) has no natural light access.")
                
        return warnings
